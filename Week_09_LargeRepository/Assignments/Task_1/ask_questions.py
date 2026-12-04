# Created by Claude Code (claude-opus-5-5)
"""Week 09 Task 1: ask Claude Code the 4 dragon-rider questions and record
answers, token usage and inference time.

Each question is sent with headless Claude Code (`claude -p --output-format json`),
run inside the dragon-rider repo. All 4 questions share one session (question 1
starts it, 2-4 `--resume` it), so Task 2 can continue the same session later.

The results go to results.json under the key of the setup ("task_1_basic"), so
tasks 2-4 can add their own sections to the same file.

Usage:  python ask_questions.py [--setup task_1_basic] [--model claude-opus-5-5]
"""
import argparse
import csv
import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEEK = HERE.parents[1]
REPO = WEEK / "data" / "dragon-rider"
QUESTIONS = WEEK / "data" / "questions.csv"
RESULTS = HERE / "results.json"

PROMPT = (
    "Answer the following question (a Stack Overflow style post, in HTML) about "
    "the dragon-rider library whose source code is in the current directory. "
    "Look into the repository as needed and give a concrete, practical answer. "
    "Do not modify any files.\n\nQUESTION:\n{q}"
)
# Read-only tools only: the assistant may browse but never change the repo.
ALLOWED = "Read,Grep,Glob,Bash(ls:*),Bash(find:*),Bash(grep:*),Bash(cat:*)"
DISALLOWED = "Write,Edit,NotebookEdit"


def load_questions():
    with open(QUESTIONS, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    return [r[0].strip() for r in rows[1:] if r and r[0].strip()]


def ask(question, session_id, model):
    cmd = ["claude", "-p", PROMPT.format(q=question), "--output-format", "json",
           "--allowedTools", ALLOWED, "--disallowedTools", DISALLOWED]
    if model:
        cmd += ["--model", model]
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
    ap = argparse.ArgumentParser()
    ap.add_argument("--setup", default="task_1_basic")
    ap.add_argument("--model", default="claude-opus-5-5")
    args = ap.parse_args()

    results = json.loads(RESULTS.read_text(encoding="utf-8")) if RESULTS.exists() else {}
    entries, session_id = [], None
    for i, q in enumerate(load_questions(), 1):
        print(f"Question {i} ...", flush=True)
        out, wall = ask(q, session_id, args.model)
        session_id = out.get("session_id", session_id)
        u = out.get("usage", {})
        tokens = {
            "input": u.get("input_tokens", 0),
            "cache_creation_input": u.get("cache_creation_input_tokens", 0),
            "cache_read_input": u.get("cache_read_input_tokens", 0),
            "output": u.get("output_tokens", 0),
        }
        tokens["total"] = sum(tokens.values())
        entries.append({
            "question_id": i,
            "question": q,
            "answer": out.get("result", ""),
            "tokens": tokens,
            "inference_time_s": round(out.get("duration_ms", 0) / 1000, 2),
            "api_time_s": round(out.get("duration_api_ms", 0) / 1000, 2),
            "wall_clock_s": round(wall, 2),
            "num_turns": out.get("num_turns"),
            "cost_usd": out.get("total_cost_usd"),
            "is_error": out.get("is_error", False),
        })
        print(f"  {tokens['total']} tokens, {entries[-1]['inference_time_s']} s", flush=True)

    results[args.setup] = {
        "description": "Plain question answering, no agents.md, no special instructions",
        "tool": "Claude Code (headless, claude -p)",
        "model": args.model,
        "session_id": session_id,
        "run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "totals": {
            "tokens": sum(e["tokens"]["total"] for e in entries),
            "output_tokens": sum(e["tokens"]["output"] for e in entries),
            "inference_time_s": round(sum(e["inference_time_s"] for e in entries), 2),
            "cost_usd": round(sum(e["cost_usd"] or 0 for e in entries), 4),
        },
        "questions": entries,
    }
    RESULTS.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved to {RESULTS}")


if __name__ == "__main__":
    main()
