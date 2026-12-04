# Created by Claude Code (claude-opus-5-5)
"""Render results.json as a human-readable results.md.

Usage:  python to_markdown.py [results.json] [results.md]
"""
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def html_to_md(text):
    """Turn the Stack Overflow style HTML of a question into plain Markdown."""
    text = text.replace("\r\n", "\n")
    text = re.sub(r"<pre[^>]*>\s*<code>(.*?)</code>\s*</pre>",
                  lambda m: "\n```\n" + m.group(1).strip("\n") + "\n```\n", text, flags=re.S)
    text = re.sub(r"<code>(.*?)</code>", r"`\1`", text, flags=re.S)
    text = re.sub(r'<a href="([^"]*)"[^>]*>(.*?)</a>', r"[\2](\1)", text, flags=re.S)
    text = re.sub(r'<img [^>]*src="([^"]*)"[^>]*/?>', r"(image: \1)", text)
    text = re.sub(r"</?p>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def demote_headings(md, levels=2):
    """Push the answer's own headings down so they nest under ours."""
    out, in_code = [], False
    for line in md.splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
        m = re.match(r"(#{1,6}) ", line)
        if not in_code and m:
            depth = min(len(m.group(1)) + levels, 6)
            line = "#" * depth + line[len(m.group(1)):]
        out.append(line)
    return "\n".join(out)


def render(results):
    lines = ["<!-- Created by Claude Code (claude-opus-5-5) -->",
             "# Week 09: dragon-rider questions, results", ""]
    for key, s in results.items():
        t = s["totals"]
        lines += [f"## Setup `{key}`", "",
                  f"- **Description:** {s['description']}",
                  f"- **Tool / model:** {s['tool']}, `{s['model']}`",
                  f"- **Session ID:** `{s['session_id']}`",
                  f"- **Run at:** {s['run_at']}", "",
                  "| Q | Turns | Input | Cache write | Cache read | Output | Total tokens | Inference time | Cost |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for q in s["questions"]:
            k = q["tokens"]
            lines.append(f"| {q['question_id']} | {q['num_turns']} | {k['input']:,} | "
                         f"{k['cache_creation_input']:,} | {k['cache_read_input']:,} | "
                         f"{k['output']:,} | {k['total']:,} | {q['inference_time_s']} s | "
                         f"${q['cost_usd']:.2f} |")
        lines += [f"| **Total** | | | | | **{t['output_tokens']:,}** | **{t['tokens']:,}** | "
                  f"**{t['inference_time_s']} s** | **${t['cost_usd']:.2f}** |", ""]
        for q in s["questions"]:
            lines += [f"### Question {q['question_id']}", "",
                      f"*{q['tokens']['total']:,} tokens, {q['inference_time_s']} s, "
                      f"{q['num_turns']} turns*", "",
                      "<details><summary>Question text</summary>", "",
                      html_to_md(q["question"]), "", "</details>", "",
                      "#### Answer", "", demote_headings(q["answer"].strip(), 3), "", "---", ""]
    return "\n".join(lines)


def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "results.json"
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(".md")
    dst.write_text(render(json.loads(src.read_text(encoding="utf-8"))), encoding="utf-8")
    print(f"Wrote {dst}")


if __name__ == "__main__":
    main()
