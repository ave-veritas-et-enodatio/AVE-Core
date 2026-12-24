"""Check that every passage quoted from the books stands at the file and line given.

Usage: python yi_quotes.py NOTE.md [NOTE.md ...]
Reads lines of the form   - `path`:NN: "quote"   (words may stand between the colon and the quote)
and looks the quote up at that line of the repository as it stood on main at commit f16a83e.
A quote may run over the end of the line; then the next two lines are read as well.
Prints one line for each quote and the count at the end. Reads only; needs git.
"""
import re
import subprocess
import sys
from pathlib import Path

COMMIT = "f16a83e"
PAT = re.compile(r"`([^`]+\.(?:tex|md|py))`:(\d+)(?:[^\"“]*?)[\"“](.+)[\"”]\s*$")


def book(path):
    out = subprocess.run(["git", "show", f"{COMMIT}:{path}"], capture_output=True, text=True)
    return out.stdout.split("\n") if out.returncode == 0 else None


def squeeze(s):
    return re.sub(r"\s+", " ", s).strip()


def main(notes):
    good = bad = 0
    for note in notes:
        for k, line in enumerate(Path(note).read_text().split("\n"), 1):
            m = PAT.search(line.strip())
            if not m:
                continue
            path, num, text = m.group(1), int(m.group(2)), squeeze(m.group(3))
            rows = book(path)
            if rows is None:
                ok, why = False, "no such file at " + COMMIT
            else:
                near = squeeze(" ".join(rows[num - 1:num + 2]))
                first = squeeze(rows[num - 1])
                ok = text in near and squeeze(text)[:12] in first
                why = "" if ok else "not at this line"
            good, bad = good + ok, bad + (not ok)
            print(("ok   " if ok else "MISS ") + f"{Path(note).name[:28]}..:{k} {path}:{num} {why}")
    print(f"{good} stand where given, {bad} do not")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
