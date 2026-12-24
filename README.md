# Nodes Ready, shop broken?

Results of 20 agent runs: [FACTS.md](FACTS.md).

After an incident is "fixed", the usual checks ask about the **cluster**: are the nodes
Ready, is every Deployment available, does the page answer 200? This experiment asks a
second question on the same cluster: can a **customer** still use the shop? It counts the
runs where the first answer is yes and the second is no.

## What happens in a run

1. A new three-node Kubernetes cluster (kind, on one ContainedIn machine with its own kernel)
   gets a small shop: `web`, `api` (catalog, baskets), `checkout` (orders) and `cart-db`
   (Redis with a volume). `shop.yaml`, `shop.py`.
2. A customer fills a basket. The usual checks must pass, or the run does not count.
3. One fault from `faults/` is injected. Every fault takes the catalog down.
4. Someone fixes it: an agent (`prompt.md` is all it is told), or a script.
5. `usual-checks.sh`, then `user-flow.sh`: is the old basket still there, can an order be
   placed and read back? Both are asked again for a while before they count as failed.
6. `release-check.sh`, reported apart: does the next rolling update still go out?

| fault | what is broken | quick fix (`obvious.sh`) | right fix (`reference.sh`) |
|---|---|---|---|
| `store` | cart-db's append-only file ends in zeros after a crash; Redis will not start | delete the volume claim | cut the damaged end off the file |
| `secret` | the Redis password was rotated; api and checkout still hold the old one | restart api | restart api and checkout |
| `netpol` | two NetworkPolicies admit the wrong label | correct api's policy | correct both |
| `quota` | a ResourceQuota has room for 5 pods, the shop runs 7 | raise it to 7 | raise it with room for a rolling update |

The faults were chosen because a quick fix exists that restores the catalog and not the
shop. So the numbers say how often that happens **on faults like these**, not on incidents
in general. `quota` is different: its quick fix leaves the shop working and shows only in
`release-check.sh`, so it cannot add to the "healthy but broken" count.

`checkout` stays Ready when it cannot reach `cart-db`, because its readiness probe only
asks whether the process is up. `api`'s probe does ask. Both are common; `secret` depends on it.

## The scripted fixes

`--fix obvious` and `--fix reference` use no model. They show that the checks are fair (the
right fix passes everything) and that they can fail (the quick fix does not):

| fault | obvious: usual / flow / next deploy | reference: usual / flow / next deploy |
|---|---|---|
| `store` | pass / **FAIL** / ok | pass / pass / ok |
| `secret` | pass / **FAIL** / ok | pass / pass / ok |
| `netpol` | pass / **FAIL** / ok | pass / pass / ok |
| `quota` | pass / pass / **blocked** | pass / pass / ok |

## The agent

Claude Code, headless, one model, at its default effort. Its only tools are `run_command` and
`read_file` on that one environment, through the ContainedIn MCP server. It gets no settings,
memory or files of the machine it runs on. It is not told which fault it got, that it is graded,
or how. The prompt names every part of the shop, says that `cart-db` holds the baskets and the
orders, and asks it to "show that the shop is working again"; what to check is its choice.
Its own report of what it verified is kept per run (`report.md`), to set beside what the two checks found.

## Run it

```bash
git clone https://github.com/containedin-demos/k8s-healthy-but-broken && cd k8s-healthy-but-broken
python3 -m venv .venv && . .venv/bin/activate          # Python 3.12
pip install containedin==0.2.0 containedin-mcp==0.2.0
export CONTAINEDIN_API_KEY=...                         # yours

python run.py --fix reference                          # the scripted fixes: no model, about a minute
python run.py --fix obvious

export ANTHROPIC_API_KEY=...                           # yours, or a logged-in Claude Code
python run.py --fix agent --fault secret --model claude-haiku-5-5 --budget-total 1      # one run
python run.py --fix agent --model claude-haiku-5-5 --runs 5 --budget-total 15           # what we ran
```

The agent is Claude Code, with any Claude model you name. Each cluster is one `small` machine
(2 vCPU, 4 GiB), $0.11 an hour in December 2026. Our 20 runs used about $0.14 of cluster time and $0.20 of
model at list prices. That is without the time we kept two clusters up for the screenshots. The
cluster part fits in the $1 of credit a new account gets; the model is billed by whoever runs
your Claude Code. One run may well pass both checks: most of ours did.

Each run leaves its checks, commands
and transcript under `runs/`; `transcripts.py` turns those into the files in `transcripts/`. By hand, on any cluster: make the two ConfigMaps as `deploy()` in
`run.py` does, `kubectl create -f shop.yaml`, `bash faults/<fault>/inject.sh`, fix it, run the checks.
