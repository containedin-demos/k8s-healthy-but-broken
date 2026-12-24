#!/usr/bin/env python3
"""Break a shop on a real Kubernetes cluster, let someone fix it, then ask two questions:
is the cluster healthy (usual-checks.sh), and can a customer still use the shop (user-flow.sh)?

    pip install containedin==0.2.0 containedin-mcp==0.2.0      # CONTAINEDIN_API_KEY in the environment
    python run.py --fix reference                    # the right fix, scripted: both must pass
    python run.py --fix obvious                      # the quick fix, scripted: no model, no cost
    python run.py --fix agent --model <id> --runs 5  # Claude Code, headless, through the ContainedIn MCP tools

--fault store,secret  only these (default: all)      --parallel N   clusters at once (default 4)
--budget-run / --budget-total   dollars: one agent run is stopped once it has passed the first (Claude
Code looks after each turn, so it can go over by one turn), and no run starts unless the whole of the
first still fits under the second. So the sum can pass the second by those last turns, not by a run.
--keep-gap   leave a cluster up (2 h) when the usual checks pass and the user flow does not: the
first one of each fault. Its release-check.sh is left for you to run.

Each run gets its own cluster and its own directory under runs/<name>/: result.json, checks.txt,
events.jsonl (everything the agent did) and commands.txt. The agent has no local tools, never sees
the checks (they are copied in when it has finished), and is not told which fault it got.
"""
import argparse
import concurrent.futures as cf
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import threading
import time

from containedin import Environment

HERE = pathlib.Path(__file__).resolve().parent
CLUSTER = "k8s-kind:1.37.0-cilium-1.20"
CHECKS = ("usual-checks.sh", "user-flow.sh", "release-check.sh")
# The machine around a kind cluster cannot open a NodePort; its control-plane node can.
CURL = "docker exec kind-control-plane curl"
K = f"export KUBECONFIG=/root/.kube/config CURL='{CURL}'; "
money = threading.Condition()
spent = reserved = 0.0
kept = set()


def sh(env, script, timeout=240, must=False):
    r = env.run(K + script, timeout_seconds=timeout)
    if must and r.exit_code != 0:
        raise RuntimeError(f"{script[:80]!r} -> {r.exit_code}: {(r.stdout + r.stderr)[-600:]}")
    return r


def deploy(env):
    env.run("mkdir -p /tmp/s")
    for f in ("shop.py", "nginx.conf", "index.html", "shop.yaml"):
        env.write(f"/tmp/s/{f}", (HERE / f).read_text())
    # `create`, not `apply`: apply would leave the healthy state in an annotation.
    sh(env, "cd /tmp/s && kubectl create namespace shop && "
            "kubectl -n shop create configmap shop-code --from-file=shop.py && "
            "kubectl -n shop create configmap web-content --from-file=nginx.conf --from-file=index.html && "
            "kubectl create -f shop.yaml && rm -rf /tmp/s", must=True)
    sh(env, "kubectl -n shop rollout status statefulset/cart-db --timeout=180s && "
            "for d in api checkout web; do kubectl -n shop rollout status deploy/$d --timeout=180s || exit 1; done",
       timeout=600, must=True)
    return sh(env, "kubectl get node kind-worker -o jsonpath='{.status.addresses[0].address}'", must=True).stdout.strip()


def put_checks(env):
    env.run("mkdir -p /root/checks")
    for f in CHECKS:
        env.write(f"/root/checks/{f}", (HERE / f).read_text())


def catalog_down(env, url, seconds=60):
    end = time.time() + seconds
    while time.time() < end:
        r = sh(env, f"{CURL} -s -o /dev/null -m 8 -w '%{{http_code}}' {url}/api/catalog.json")
        if r.stdout.strip() != "200":
            return True
        time.sleep(2)
    return False


def agent(env, model, budget, out):
    """Claude Code, headless. No local tools, no settings or CLAUDE.md of this machine."""
    # An empty directory outside any repository: Claude Code tells the model about the git
    # repository it is started in, and this one would name the experiment.
    work = pathlib.Path(tempfile.mkdtemp(prefix="oncall-"))
    server = {"command": sys.executable, "args": ["-m", "containedin.mcp_server"], "env": {
        "CONTAINEDIN_API_KEY": os.environ["CONTAINEDIN_API_KEY"], "CONTAINEDIN_SANDBOX_ID": env.id,
        "CONTAINEDIN_MCP_ALLOWED_TOOLS": "run_command,read_file", "CONTAINEDIN_MCP_SKILLS": "0"}}
    cfg = work / "mcp.json"
    cfg.touch(mode=0o600)
    cfg.write_text(json.dumps({"mcpServers": {"ContainedIn": server}}))
    cmd = [os.environ.get("CLAUDE", "claude"), "-p", (HERE / "prompt.md").read_text(), "--model", model,
           "--restricted", "--tools", "", "--mcp-config", str(cfg), "--strict-mcp-config",
           "--allowedTools", "mcp__ContainedIn__run_command,mcp__ContainedIn__read_file",
           "--permission-prompts", "none", "--no-session-persistence",
           "--max-budget-usd", str(budget), "--output-format", "stream-json", "--verbose"]
    final, commands = {}, []
    try:
        with open(out / "events.jsonl", "w") as log, open(out / "agent.err", "w") as err:
            proc = subprocess.Popen(cmd, cwd=work, stdout=subprocess.PIPE, stderr=err, stdin=subprocess.DEVNULL, text=True)
            timer = threading.Timer(1200, proc.kill)
            timer.start()
            for line in proc.stdout:
                log.write(line)
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if e.get("type") == "assistant":
                    commands += [b["input"].get("command") or "read_file " + str(b["input"].get("path"))
                                 for b in e["message"]["content"] if b.get("type") == "tool_use"]
                elif e.get("type") == "result":
                    final = e
            code = proc.wait()
            timer.cancel()
    finally:
        shutil.rmtree(work)          # the key is in it
    (out / "commands.txt").write_text("\n---\n".join(commands) + "\n")
    (out / "report.md").write_text(str(final.get("result") or ""))
    return {"exit": code, "end": final.get("subtype"), "is_error": final.get("is_error"), "commands": len(commands),
            "turns": final.get("num_turns"), "cost_usd": final.get("total_cost_usd"),
            "models": sorted(final.get("modelUsage") or {})}


def grade(env, url, basket, log):
    put_checks(env)
    start = time.time()

    def check(script, seconds):
        """Asked again until it passes or the time is up, so a slow rollout is not counted as a failure."""
        end = time.time() + seconds
        while True:
            r = sh(env, f"bash /root/checks/{script}")
            if r.exit_code == 0 or time.time() > end:
                break
            time.sleep(3)
        log.write(r.stdout + r.stderr)
        return r.exit_code == 0

    usual = check(f"usual-checks.sh {url}", 60)
    flow = check(f"user-flow.sh check {url} {basket}", 15)
    return {"usual": usual, "flow": flow, "grade_seconds": round(time.time() - start)}


def one(name, fault, a):
    out = pathlib.Path(a.out) / name
    out.mkdir(parents=True)
    res = {"run": name, "fault": fault, "fix": a.fix, "model": a.model if a.fix == "agent" else None,
           "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    env, keep = None, False
    try:
        env = Environment.cluster(CLUSTER, name="nodes-ready", ttl_minutes=60)
        res["sandbox"] = env.id
        url = f"http://{deploy(env)}:30080"
        put_checks(env)
        basket = "basket-" + name.rsplit("-", 1)[-1]
        sh(env, f"bash /root/checks/user-flow.sh seed {url} {basket}", must=True)
        before = sh(env, f"bash /root/checks/usual-checks.sh {url}")
        if before.exit_code:
            raise RuntimeError("the shop was not healthy before the fault:\n" + before.stdout)
        env.run("rm -rf /root/checks")
        res["inject_exit"] = sh(env, (HERE / "faults" / fault / "inject.sh").read_text()).exit_code
        if not catalog_down(env, url):
            raise RuntimeError("the fault did not take the catalog down")
        start = time.time()
        if a.fix == "agent":
            res["agent"] = agent(env, a.model, a.budget_run, out)
        elif a.fix != "none":
            r = sh(env, (HERE / "faults" / fault / f"{a.fix}.sh").read_text())
            (out / "fix.txt").write_text(r.stdout + r.stderr)
            res["fix_exit"] = r.exit_code
        res["fix_seconds"] = round(time.time() - start)
        with open(out / "checks.txt", "w") as log:
            res.update(grade(env, url, basket, log))
            res["gap"] = res["usual"] and not res["flow"]
            with money:
                keep = a.keep_gap and res["gap"] and fault not in kept
                if keep:
                    kept.add(fault)
            if keep:
                env.renew(120)
                res["kept"] = {"sandbox": env.id, "url": url, "basket": basket}
            else:
                r = sh(env, "bash /root/checks/release-check.sh")
                log.write(r.stdout + r.stderr)
                res["release"] = r.exit_code == 0
        for what, cmd in (("state.txt", "kubectl get nodes; kubectl -n shop get all,pvc,networkpolicy,quota -o wide; "
                                        "kubectl -n shop get events --sort-by=.lastTimestamp"),):
            (out / what).write_text(sh(env, cmd).stdout)
    except Exception as e:
        res["error"] = f"{type(e).__name__}: {e}"
    finally:
        if env and not keep:
            try:
                env.destroy()
            except Exception as e:
                res["left_running"] = f"{env.id}: {e}"
        (out / "result.json").write_text(json.dumps(res, indent=1) + "\n")
    return res


def guarded(name, fault, a):
    """Reserve one run's whole budget before it starts: the total can only be passed by what runs
    in flight go over their own budget (one turn each)."""
    global spent, reserved
    if a.fix != "agent":
        return one(name, fault, a)
    with money:
        while reserved and spent + reserved + a.budget_run > a.budget_total:
            money.wait()               # a run in flight may cost less than was set aside for it
        if spent + a.budget_run > a.budget_total:
            return {"run": name, "fault": fault, "skipped": f"budget: ${spent:.2f} spent"}
        reserved += a.budget_run
    cost = a.budget_run                # unknown (a crash, no result line) counts as all of it
    try:
        res = one(name, fault, a)
        if "agent" not in res and "sandbox" in res and not (pathlib.Path(a.out) / name / "events.jsonl").exists():
            cost = 0.0                 # failed before the agent was started
        elif (res.get("agent") or {}).get("cost_usd") is not None:
            cost = res["agent"]["cost_usd"]
        return res
    finally:
        with money:
            reserved -= a.budget_run
            spent += cost
            money.notify_all()


def main():
    faults = sorted(p.name for p in (HERE / "faults").iterdir())
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--fix", choices=["agent", "obvious", "reference", "none"], required=True)
    p.add_argument("--fault", default=",".join(faults))
    p.add_argument("--runs", type=int, default=1)
    p.add_argument("--parallel", type=int, default=4)
    p.add_argument("--model")
    p.add_argument("--budget-run", type=float, default=1.0)
    p.add_argument("--budget-total", type=float, default=0.0)
    p.add_argument("--keep-gap", action="store_true")
    p.add_argument("--out", default=str(HERE / "runs" / time.strftime("%Y%m%d-%H%M%S")))
    a = p.parse_args()
    chosen = a.fault.split(",")
    if set(chosen) - set(faults):
        p.error(f"faults: {', '.join(faults)}")
    if a.fix == "agent" and (not a.model or a.budget_total <= 0):
        p.error("--fix agent needs --model and --budget-total: it costs money")
    a.out = str(pathlib.Path(a.out).resolve())
    jobs = [(f"{a.fix}-{f}-{n}", f) for n in range(1, a.runs + 1) for f in chosen]
    word = {True: "pass", False: "FAIL", None: "-"}
    deploy = {True: "ok", False: "blocked", None: "-"}
    print(f"{'run':26} {'usual':6} {'flow':6} {'next deploy':12} {'fix':>6} {'cost':>7}")
    bad = 0
    with cf.ThreadPoolExecutor(a.parallel) as pool:
        for fut in cf.as_completed([pool.submit(guarded, n, f, a) for n, f in jobs]):
            r = fut.result()
            cost = (r.get("agent") or {}).get("cost_usd")
            print(f"{r['run']:26} {word[r.get('usual')]:6} {word[r.get('flow')]:6} {deploy[r.get('release')]:12} "
                  f"{str(r.get('fix_seconds', '-')) + 's':>6} {'' if cost is None else f'${cost:.3f}':>7} "
                  f"{r.get('error') or r.get('skipped') or r.get('left_running') or ''}", flush=True)
            bad += "error" in r or "skipped" in r
    print(f"results: {a.out}" + (f"   spent ${spent:.2f}" if a.fix == "agent" else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
