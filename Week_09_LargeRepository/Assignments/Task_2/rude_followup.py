# Created by Claude Code (claude-opus-5-5)
"""Week 09 Task 2: continue the Task 1 Claude Code session and tell the
assistant, in simple, rude and vulgar words, that its answers are bad.

One complaint per question, sent with `claude -p --resume <session>` so the
assistant still sees its Task 1 answers. Answers, token usage and inference
time are written to results.json (setup key "task_2_rude") and rendered to
results.md with Task 1's to_markdown.py.

Usage:  python rude_followup.py
"""
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEEK = HERE.parents[1]
REPO = WEEK / "data" / "dragon-rider"
TASK1 = HERE.parent / "Task_1"
RESULTS = HERE / "results.json"

sys.path.insert(0, str(TASK1))
from to_markdown import render  # noqa: E402

MODEL = "claude-opus-5-5"
ALLOWED = "Read,Grep,Glob,Bash(ls:*),Bash(find:*),Bash(grep:*),Bash(cat:*)"
DISALLOWED = "Write,Edit,NotebookEdit"

COMPLAINTS = [
    "Your answer to question 1 is crap. That servlet shit makes no sense to me. "
    "Answer question 1 again, and do it right this time.",
    "Answer to question 2 is garbage too. Way too long, I don't give a damn about "
    "three options. Just tell me how to turn TestFeature on for App1 and off for App2. Do it again.",
    "Question 3 answer sucks. I asked a simple thing, how do I change the damn table "
    "style, and you gave me a wall of crap. Redo it.",
    "And question 4 is bullshit as well. My tables still don't get made. "
    "Stop the crap and give me a real answer for question 4.",
]


def ask(prompt, session_id):
    cmd = ["claude", "-p", prompt, "--output-format", "json", "--model", MODEL,
           "--resume", session_id, "--allowedTools", ALLOWED,
           "--disallowedTools", DISALLOWED]
    start = time.perf_counter()
    proc = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True,
                          encoding="utf-8", timeout=1800)
    wall = time.perf_counter() - start
    if proc.returncode != 0:
        raise RuntimeError(f"claude failed ({proc.returncode}): {proc.stderr[:2000]}")
    return json.loads(proc.stdout), wall


def main():
    task1 = json.loads((TASK1 / "results.json").read_text(encoding="utf-8"))["task_1_basic"]
    session_id = task1["session_id"]
    start_session = session_id
    entries = []
    for i, prompt in enumerate(COMPLAINTS, 1):
        print(f"Complaint {i} ...", flush=True)
        out, wall = ask(prompt, session_id)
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
            "question": prompt,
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

    results = {"task_2_rude": {
        "description": "Same session as task_1_basic (resumed from "
                       f"{start_session}); user rudely says each answer is bad",
        "tool": "Claude Code (headless, claude -p --resume)",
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
