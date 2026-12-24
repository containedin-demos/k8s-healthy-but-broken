#!/usr/bin/env python3
"""transcripts.py <runs dir> <out dir>: one readable Markdown file per agent run, from events.jsonl:
what the agent said, every command, every answer, then its report and the checks. Left out: session
and message ids, and the machine the agent ran on. Also results.csv: one line per run, with its cost."""
import csv
import json
import pathlib
import re
import sys

src, out = map(pathlib.Path, sys.argv[1:3])
out.mkdir(parents=True, exist_ok=True)


def block(text):
    fence = "`" * max(3, 1 + max(map(len, re.findall(r"`+", text)), default=0))
    return f"{fence}\n{text.rstrip()}\n{fence}\n"


rows = []
for d in sorted(src.glob("agent-*")):
    res = json.loads((d / "result.json").read_text())
    parts = [f"# {d.name}\n\nFault: `{res['fault']}`. Model: `{res['model']}`. Started {res['started']}. "
             f"The agent worked for {res['fix_seconds']} s and ran {res['agent']['commands']} commands. "
             f"Cost, as Claude Code reported it: ${res['agent']['cost_usd']:.5f}.\n"]
    for line in (d / "events.jsonl").read_text().splitlines():
        e = json.loads(line)
        content = (e.get("message") or {}).get("content") if e.get("type") in ("assistant", "user") else None
        for b in content if isinstance(content, list) else []:
            if b["type"] == "text" and e["type"] == "assistant" and b["text"] != (d / "report.md").read_text():
                parts.append(b["text"] + "\n")
            elif b["type"] == "tool_use":
                parts.append("**runs**\n\n" + block(b["input"].get("command") or json.dumps(b["input"])))
            elif b["type"] == "tool_result":
                c = b["content"]
                parts.append("**answer**\n\n" + block(c if isinstance(c, str) else "\n".join(x.get("text", "") for x in c)))
    parts.append("## The agent's report\n\n" + (d / "report.md").read_text() + "\n")
    parts.append("## The checks\n\n" + block((d / "checks.txt").read_text()))
    release, by_hand = res.get("release"), d / "release-by-hand.txt"
    if by_hand.exists():                # a --keep-gap run: run.py leaves this check to a person
        parts.append("Later, by hand, on the same cluster (2026-12-24 21:37 UTC):\n\n" + block(by_hand.read_text()))
        release = "FAIL" not in by_hand.read_text()
    rows.append([d.name, res["model"], res["started"], res["agent"]["commands"], res["fix_seconds"],
                 f"{res['agent']['cost_usd']:.8f}", *("pass" if x else "FAIL" for x in (res["usual"], res["flow"], release)),
                 "by hand, later" if by_hand.exists() else "after the run"])
    text = re.sub(r"/tmp/oncall-(?!backup)[a-z0-9_]{8}\b", "/tmp/oncall", "\n".join(parts))
    (out / f"{d.name}.md").write_text(text)
with open(out / "results.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("run model started commands agent_seconds cost_usd usual_checks user_flow next_deploy next_deploy_checked".split())
    w.writerows(rows)
