#!/usr/bin/env python3
"""Find accessibility problems (WCAG 2.2 AA) in GitBook markdown pages.

  docs_a11y.py --base REF    lines added since REF, reported to GitHub Actions
  docs_a11y.py FILE [...]    every line of the given pages

Exits 1 when it finds something. Standard library only.
"""
import argparse
import html
import os
import pathlib
import re
import subprocess
import sys

MAX_CODE = 60  # characters that fit GitBook's content column without scrolling
MAX_TABLE = 593  # width of that column in pixels
MIN_COLUMN = 100  # rough pixels taken by a column with no width set
SKIP = (".claude/", ".github/")

FENCE_RE = re.compile(r"^(?P<lead>[ \t>]*(?:(?:[-*+]|\d+[.)])[ \t]+)*)(?P<mark>`{3,}|~{3,})(?P<info>[^`]*)$")
CODE_TAG_RE = re.compile(r"\{%\s*code\b[^%]*%\}")
WRAP_RE = re.compile(r"""overflow=["']wrap["']""")
PRE_RE = re.compile(r"<pre\b([^>]*)>(.*?)</pre>", re.S | re.I)
VIDEO_RE = re.compile(
    r"""\{%\s*embed\s+url=["']https?://(?:[\w-]+\.)*"""
    r"""(?:vimeo\.com|youtube\.com|youtube-nocookie\.com|youtu\.be|loom\.com|wistia\.com|drive\.google\.com/file)\b[^%]*%\}""")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]\n]*\]\(")
BLANK_LINK_RE = re.compile(r"(?<!!)\[(?:\s|&nbsp;|\u200b|!\[\s*\]\([^)\n]*\))*\]\([^)\n]")
# GitBook writes these inside headings and leaves them out of the page.
HEADING_ANCHOR_RE = re.compile(r"""<a\b(?=[^>]*\bhref=["']#)(?=[^>]*\bid=)[^>]*>""", re.I)
A_RE = re.compile(r"<a\b[^>]*\bhref=[^>]*>(.*?)</a>", re.S | re.I)

WRAP_MSG = (f"This code block has a line over {MAX_CODE} characters, so it can scroll sideways, which some browsers "
            "don't allow by keyboard. "
            'Put it inside {% code overflow="wrap" %} … {% endcode %}.')
QUOTE_MSG = (f"This code block has a line over {MAX_CODE} characters, and GitBook ignores wrapping inside a quote. "
             'Move the block out of the quote and put it inside {% code overflow="wrap" %} … {% endcode %}.')
CARD_MSG = "`data-card-target` renders as a link with no name. Remove that column and link the card's title instead."
LINK_MSG = "This link has no text, so screen readers can't name it. Add text, or remove the link."
SUMMARY_MSG = "Keep links and buttons out of an expandable's title. Move this one into the body."
TABLE_MSG = ("These column widths add up to about {}px, more than the {}px page column, so the table scrolls sideways. "
             "Make the columns narrower.")
VIDEO_MSG = "Add a sentence before this video saying what it shows. The player itself has no name for screen readers."


def code_blocks(lines):
    """Fenced blocks as dicts; `start` and `end` are 0-based indexes of the fence lines."""
    out, cur = [], None
    for i, raw in enumerate(lines):
        line = raw.rstrip("\r")
        if cur:
            close = line.strip(" \t>")
            if set(close) == {cur["mark"][0]} and len(close) >= len(cur["mark"]):
                cur.update(end=i, closed=True)
                out.append(cur)
                cur = None
            continue
        m = FENCE_RE.match(line)
        if m:
            tag = next((j for j in range(i - 1, -1, -1) if lines[j].strip(" \t\r>")), None)
            tag = tag if tag is not None and CODE_TAG_RE.search(lines[tag]) else None
            cur = {"start": i, "end": len(lines) - 1, "closed": False, "tag": tag, **m.groupdict()}
    return out + ([cur] if cur else [])


def longest(lines, block):
    """Length of the block's longest line, without the indent or quote marks around the block."""
    lead = block["lead"]
    best = 0
    for raw in lines[block["start"] + 1:block["end"] + (not block["closed"])]:
        line = raw.rstrip()
        if ">" in lead:
            line = re.sub(r"^[ \t]*(?:>[ \t]?)+", "", line)
        else:
            line = line[min(len(lead), len(line) - len(line.lstrip())):]
        best = max(best, len(line.expandtabs(4)))
    return best


def touched(added, first, last):
    """True if any line from `first` to `last` (0-based) is new. `added` None means every line is."""
    return added is None or any(n in added for n in range(first + 1, last + 2))


def needs_wrap(lines, added):
    for b in code_blocks(lines):
        first = b["start"] if b["tag"] is None else b["tag"]
        if b["info"].strip().lower().startswith("mermaid") or not touched(added, first, b["end"]):
            continue
        wrapped = b["tag"] is not None and WRAP_RE.search(lines[b["tag"]])
        if longest(lines, b) > MAX_CODE and (">" in b["lead"] or not wrapped):
            yield b


def wrap_code(text, added=None):
    """Turn on wrapping for new code blocks with long lines. Returns (text, blocks changed)."""
    lines = text.split("\n")
    done = 0
    for b in reversed(list(needs_wrap(lines, added))):
        lead = b["lead"]
        if lead.strip() or not b["closed"]:
            continue  # quotes, list markers and unclosed blocks need a person
        if b["tag"] is not None:
            tag = re.sub(r"""\s*overflow=["'][^"']*["']""", "", lines[b["tag"]])
            lines[b["tag"]] = re.sub(r"(\{%\s*code\b)", r'\1 overflow="wrap"', tag, count=1)
        else:
            eol = "\r" if lines[b["start"]].endswith("\r") else ""
            lines.insert(b["end"] + 1, lead + "{% endcode %}" + eol)
            lines.insert(b["start"], lead + '{% code overflow="wrap" %}' + eol)
        done += 1
    return "\n".join(lines), done


def blank(m):
    return "\n" * m.group(0).count("\n")


def has_name(inner):
    """True if a link's HTML content gives it a name: text, or an image with alt text."""
    if re.search(r"""<img\b[^>]*\balt=["'][^"']*[^\s"']""", inner, re.I) or re.search(r"!\[[^\]]*\S[^\]]*\]\(", inner):
        return True
    text = html.unescape(re.sub(r"<[^>]*>|!\[\s*\]\([^)]*\)", "", inner))
    return bool(text.replace("\u200b", "").strip())


def table_width(table):
    """Rough pixel width of a table that sets column widths, else 0."""
    head = re.search(r"<tr\b.*?</tr>", table, re.S | re.I)
    cols = [c for c in re.findall(r"<th\b([^>]*)>", head.group(0) if head else "", re.I) if "data-hidden" not in c]
    widths = [re.search(r"""\bwidth=["']?(\d+)""", c) for c in cols]
    return sum(int(w.group(1)) if w else MIN_COLUMN for w in widths) if any(widths) else 0


def introduced(lines, i):
    """True if the video tag on line `i` follows a paragraph or has a caption."""
    for line in lines[i + 1:]:
        if line.strip():
            j = next((k for k in range(i + 1, len(lines)) if re.search(r"\{%\s*endembed", lines[k])), None)
            tags = next((k for k in range(i + 1, len(lines)) if "{%" in lines[k]), None)
            if j is not None and j == tags and any(l.strip() for l in lines[i + 1:j]):
                return True
            break
    before = next((l.strip() for l in reversed(lines[:i]) if l.strip()), "")
    return bool(before) and not re.match(r"#{1,6}\s|\{%|<|!\[|---|\|", before)


def check(text, added=None):
    """Problems on the page as sorted (line, message). `added`: 1-based new lines, or None for all."""
    lines = text.split("\n")
    found = set()

    def report(first, last, msg):
        if touched(added, first, last):
            found.add((first + 1, msg))

    for b in needs_wrap(lines, added):
        found.add((b["start"] + 1, QUOTE_MSG if ">" in b["lead"] else WRAP_MSG))

    # Blank out code and comments, keeping line numbers, so examples aren't reported.
    for b in code_blocks(lines):
        lines[b["start"]:b["end"] + 1] = [""] * (b["end"] + 1 - b["start"])
    page = re.sub(r"<!--.*?-->", blank, "\n".join(lines), flags=re.S)

    def at(pos):
        return page.count("\n", 0, pos)

    for m in PRE_RE.finditer(page):
        code = html.unescape(re.sub(r"<[^>]*>", "", m.group(2)))
        if not re.search(r"""data-overflow=["']wrap["']""", m.group(1)) and \
                max(len(l.rstrip().expandtabs(4)) for l in code.split("\n")) > MAX_CODE:
            report(at(m.start()), at(m.end()), WRAP_MSG)
    page = PRE_RE.sub(blank, page)
    page = re.sub(r"(`+)(?!`)([^\n]*?[^`\n])\1(?!`)", lambda m: "x" * len(m.group(0)), page)

    for m in re.finditer(r"data-card-target", page):
        report(at(m.start()), at(m.start()), CARD_MSG)
    for m in BLANK_LINK_RE.finditer(page):
        report(at(m.start()), at(m.start()), LINK_MSG)
    for m in A_RE.finditer(page):
        if not has_name(m.group(1)) and not HEADING_ANCHOR_RE.match(m.group(0)):
            report(at(m.start()), at(m.end()), LINK_MSG)
    for m in re.finditer(r"<summary\b[^>]*>(.*?)</summary>", page, re.S | re.I):
        if re.search(r"<(?:a|button)\b", m.group(1), re.I) or MD_LINK_RE.search(m.group(1)):
            report(at(m.start()), at(m.end()), SUMMARY_MSG)
    for m in re.finditer(r"<table\b([^>]*)>.*?(?:</thead>|</table>)", page, re.S | re.I):
        width = 0 if "data-view" in m.group(1) else table_width(m.group(0))
        if width > MAX_TABLE:
            report(at(m.start()), at(m.end()), TABLE_MSG.format(width, MAX_TABLE))
    masked = page.split("\n")
    for i, line in enumerate(masked):
        if VIDEO_RE.search(line) and not introduced(masked, i):
            report(i, i, VIDEO_MSG)
    return sorted(found)


def added_lines(diff):
    """Map each page in a unified diff to the set of its new line numbers."""
    pages, path, new, left_old, left_new = {}, None, 0, 0, 0
    for line in diff.split("\n"):
        if left_old > 0 or left_new > 0:
            if line.startswith("+"):
                if path:
                    pages[path].add(new)
                new, left_new = new + 1, left_new - 1
            elif line.startswith("-"):
                left_old -= 1
            elif not line.startswith("\\"):
                new, left_old, left_new = new + 1, left_old - 1, left_new - 1
            continue
        hunk = re.match(r"@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line)
        if hunk:
            left_old, new, left_new = int(hunk[1] or 1), int(hunk[2]), int(hunk[3] or 1)
        elif line.startswith("+++ "):
            name = line[4:].rstrip("\t\r")
            path = name[2:] if name.endswith(".md") and name.startswith("b/") and not name[2:].startswith(SKIP) else None
            if path:
                pages[path] = set()
    return pages


def new_lines(docs, *diff_args):
    """added_lines() for `git diff <diff_args>` in the `docs` checkout."""
    cmd = ["git", "-c", "core.quotepath=false", "diff", "-U0", "--no-ext-diff", "--no-color",
           "--src-prefix=a/", "--dst-prefix=b/", *diff_args, "--", "*.md"]
    return added_lines(subprocess.run(cmd, cwd=docs, check=True, capture_output=True, encoding="utf-8",
                                      errors="replace").stdout)


def read(path):
    """The page's text with its line endings unchanged."""
    return pathlib.Path(path).read_bytes().decode("utf-8", errors="replace")


def escape(text, prop=False):
    """Escape a value for a GitHub Actions `::error` line."""
    text = text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    return text.replace(":", "%3A").replace(",", "%2C") if prop else text


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", help="check only lines added since this git ref")
    ap.add_argument("files", nargs="*")
    args = ap.parse_args()
    if bool(args.base) == bool(args.files):
        ap.error("give either --base or files")
    pages = new_lines(".", f"{args.base}..HEAD") if args.base else {f: None for f in args.files}
    found = [(p, line, msg) for p, added in sorted(pages.items()) for line, msg in check(read(p), added)]
    in_actions = os.environ.get("GITHUB_ACTIONS") == "true"
    for path, line, msg in found:
        if in_actions:
            print(f"::error file={escape(path, True)},line={line},title=Accessibility::{escape(msg)}")
        else:
            print(f"{path}:{line}: {msg}")
    total = f"{len(found)} accessibility problem{'' if len(found) == 1 else 's'} in {len(pages)} changed or given page(s)."
    print(total)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        rows = [f"- `{p}` line {line}: {msg}" for p, line, msg in found]
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("\n".join(["## Docs accessibility", "", total, "", *rows]) + "\n")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
