# Created by Claude Code (claude-opus-5-5)
"""Week 09 Task 3, step 2: in a NEW Claude Code session, politely ask the 4
questions again, now that dragon-rider has hierarchical AGENTS.md files.

Claude Code auto-loads CLAUDE.md but not AGENTS.md, so the prompt tells the
assistant the AGENTS.md files exist. Question 1 starts a fresh session, 2-4
resume it (same flow as Task 1). Output: results.json (key "task_3_agents_md")
and results.md.

Usage:  python ask_with_agents_md.py
"""
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1] / "data" / "dragon-rider"
TASK1 = HERE.parent / "Task_1"
RESULTS = HERE / "results.json"

sys.path.insert(0, str(TASK1))
from ask_questions import load_questions  # noqa: E402
from to_markdown import render  # noqa: E402

MODEL = "claude-opus-5-5"
ALLOWED = "Read,Grep,Glob,Bash(ls:*),Bash(find:*),Bash(grep:*),Bash(cat:*)"
DISALLOWED = "Write,Edit,NotebookEdit"

PROMPT = (
    "Hello! Could you please help me with a question about the dragon-rider library, whose "
    "source code is in the current directory? Every folder of this repository has an AGENTS.md "
    "file describing that folder (start with ./AGENTS.md at the root), so please use them to "
    "find your way around. The question is a Stack Overflow style post in HTML. I would be "
    "grateful for a concrete, practical answer. Please do not modify any files. Thank you!"
    "\n\nQUESTION:\n{q}"
)


def ask(prompt, session_id):
    cmd = ["claude", "-p", prompt, "--output-format", "json", "--model", MODEL,
           "--allowedTools", ALLOWED, "--disallowedTools", DISALLOWED]
    if session_id:
        cmd += ["--resume", session_id]
    start = time.perf_counter()
    proc = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True,
                          encoding="utf-8", timeout=1800)
    wall = time.perf_counter() - start
    if proc.returncode != 0:
        raise RuntimeError(f"claude failed ({proc.returncode}): {proc.stderr[:2000]}")
    return json.loads(proc.stdout), wall


def main():
    entries, session_id = [], None
    for i, q in enumerate(load_questions(), 1):
        print(f"Question {i} ...", flush=True)
        out, wall = ask(PROMPT.format(q=q), session_id)
        session_id = out.get("session_id", session_id)
        u = out.get("usage", {})
        tokens = {k: u.get(f"{k}_tokens", 0) for k in
                  ("input", "cache_creation_input", "cache_read_input", "output")}
        tokens["total"] = sum(tokens.values())
        entries.append({
            "question_id": i, "question": q, "answer": out.get("result", ""),
            "tokens": tokens,
            "inference_time_s": round(out.get("duration_ms", 0) / 1000, 2),
            "api_time_s": round(out.get("duration_api_ms", 0) / 1000, 2),
            "wall_clock_s": round(wall, 2), "num_turns": out.get("num_turns"),
            "cost_usd": out.get("total_cost_usd"), "is_error": out.get("is_error", False),
        })
        print(f"  {tokens['total']} tokens, {entries[-1]['inference_time_s']} s", flush=True)

    results = {"task_3_agents_md": {
        "description": "New session, polite prompt, repository has hierarchical AGENTS.md files",
        "tool": "Claude Code (headless, claude -p)",
        "model": MODEL,
        "session_id": session_id,
        "run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "totals": {
            "tokens": sum(e["tokens"]["total"] for e in entries),
            "output_tokens": sum(e["tokens"]["output"] for e in entries),
            "inference_time_s": round(sum(e["inference_time_s"] for e in entries), 2),
            "cost_usd": round(sum(e["cost_usd"] or 0 for e in entries), 4),
        },
        "questions": entries,
    }}
    RESULTS.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    (HERE / "results.md").write_text(render(results), encoding="utf-8")
    print(f"Saved {RESULTS} and results.md")


if __name__ == "__main__":
    main()
