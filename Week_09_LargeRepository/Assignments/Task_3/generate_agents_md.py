# Created by Claude Code (claude-opus-5-5)
"""Week 09 Task 3, step 1: generate hierarchical AGENTS.md files in dragon-rider.

Claude Code has no native "hierarchical AGENTS.md" generator (/init writes a
single CLAUDE.md), so this is done with a prompt. The repo has 552 folders, too
many for one context window, so a fresh headless session runs per top-level
module (cwd = that module, so it can only write inside it). It writes an
AGENTS.md into every folder bottom-up. A final session then writes the root
AGENTS.md from the module-level ones.

Token usage and time of every generation session go to generation_stats.json.

Usage:  python generate_agents_md.py [--model claude-sonnet-5-5] [--workers 4] [--only MODULE ...]
"""
import argparse
import json
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1] / "data" / "dragon-rider"
STATS = HERE / "generation_stats.json"

ALLOWED = "Read,Glob,Grep,Write,Bash(ls:*),Bash(find:*),Bash(cat:*)"
DISALLOWED = "Edit,NotebookEdit"

MODULE_PROMPT = """You are documenting the folder `{name}` of the dragon-rider repository \
(a Java feature-toggle library; your current directory is that folder).

Crawl this folder recursively and create a file named exactly `AGENTS.md` in EVERY folder, \
including the current one and every subfolder at any depth. Work bottom-up: write the deepest \
folders first so parent files can summarize their children.

AGENTS.md is a README for AI coding agents. Each one describes only its own folder:
- Purpose: what this folder is for, in 1-3 sentences.
- Contents: the important files with a one-line description each (key classes, interfaces, \
config, resources such as SQL schemas, CSS, templates), naming main public methods, config \
keys or table names when they matter.
- Subfolders: one line per direct subfolder (details live in that subfolder's AGENTS.md).
- Notes for agents: non-obvious facts useful for answering questions or changing code (how it \
is wired, extension points, gotchas). Omit if nothing useful.

Keep files short and factual, based only on what you read. A folder that only contains one \
subfolder (e.g. Java package path segments like `src/main/java/org`) gets a 2-4 line file. \
Do not modify, delete or create any other file. When done, reply with the number of AGENTS.md \
files you wrote."""

ROOT_PROMPT = """Your current directory is the root of the dragon-rider repository (a Java \
feature-toggle library, Maven multi-module). Every module folder already has its own AGENTS.md. \
Read the module-level AGENTS.md files (one level down) and the root pom.xml, then write the root \
`AGENTS.md`: what the project is, the core concepts (feature, feature store, property store, \
event repository, flipping strategy, web console, etc. with their dragon-rider names), a table \
of all modules with one line each, how modules depend on each other, and where to look for \
common tasks (choose a store, set up the console, DB schemas, Spring integration). Also say that \
every folder has its own AGENTS.md. Do not modify any other file."""


def run(name, cwd, prompt, model):
    cmd = ["claude", "-p", prompt, "--output-format", "json", "--model", model,
           "--allowedTools", ALLOWED, "--disallowedTools", DISALLOWED]
    start = time.perf_counter()
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", timeout=3600)
    wall = time.perf_counter() - start
    try:
        out = json.loads(proc.stdout)
    except json.JSONDecodeError:
        out = {"is_error": True, "result": proc.stderr[-2000:]}
    u = out.get("usage", {})
    tokens = {k: u.get(f"{k}_tokens", 0) for k in
              ("input", "cache_creation_input", "cache_read_input", "output")}
    tokens["total"] = sum(tokens.values())
    missing = [str(d.relative_to(REPO)) for d in [cwd, *cwd.rglob("*")]
               if d.is_dir() and not (d / "AGENTS.md").exists()]
    if name == "(root)":
        missing = [] if (REPO / "AGENTS.md").exists() else ["."]
    print(f"{name}: {tokens['total']} tokens, {wall:.0f} s, missing {len(missing)}", flush=True)
    return {"module": name, "session_id": out.get("session_id"), "tokens": tokens,
            "inference_time_s": round(out.get("duration_ms", 0) / 1000, 2),
            "wall_clock_s": round(wall, 2), "num_turns": out.get("num_turns"),
            "cost_usd": out.get("total_cost_usd"), "is_error": out.get("is_error", False),
            "reply": (out.get("result") or "")[:500], "missing_after": missing}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", nargs="*", help="re-run just these modules")
    args = ap.parse_args()

    modules = sorted(d for d in REPO.iterdir() if d.is_dir() and not d.name.startswith("."))
    if args.only:
        modules = [m for m in modules if m.name in args.only]
    stats = json.loads(STATS.read_text(encoding="utf-8")) if STATS.exists() else {"runs": []}

    with ThreadPoolExecutor(args.workers) as pool:
        runs = list(pool.map(lambda m: run(m.name, m, MODULE_PROMPT.format(name=m.name),
                                           args.model), modules))
    if not args.only or "(root)" in args.only or not (REPO / "AGENTS.md").exists():
        runs.append(run("(root)", REPO, ROOT_PROMPT, args.model))

    stats["model"] = args.model
    stats["runs"] = [r for r in stats["runs"] if r["module"] not in {x["module"] for x in runs}] + runs
    all_runs = stats["runs"]
    stats["totals"] = {
        "sessions": len(all_runs),
        "tokens": sum(r["tokens"]["total"] for r in all_runs),
        "output_tokens": sum(r["tokens"]["output"] for r in all_runs),
        "inference_time_s": round(sum(r["inference_time_s"] for r in all_runs), 2),
        "cost_usd": round(sum(r["cost_usd"] or 0 for r in all_runs), 4),
        "agents_md_files": sum(1 for _ in REPO.rglob("AGENTS.md")),
        "folders": sum(1 for d in [REPO, *REPO.rglob("*")] if d.is_dir()),
    }
    STATS.write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(stats["totals"], indent=2))


if __name__ == "__main__":
    main()
