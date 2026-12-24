#!/usr/bin/env python3
"""Keep the source list of a text in a file of its own, out of the search index.

    python3 -I scripts/sources.py split FILE...   move the list to sources/<name>-sources.md beside the text
    python3 -I scripts/sources.py join FILE...    put it back into the text, to edit or check both together
    python3 -I scripts/sources.py show FILE       print the whole text with its list; changes nothing
    python3 -I scripts/sources.py check PATH...   texts with a list still in them, broken pairs, lists without a text

A text is written and checked whole, with its list under `## Sources`; `split` is the last
step before the commit. What stays under the heading is one link to the list. The numbers
in the text do not change. A text without such a list is left as it is.
"""
import argparse
import os
from pathlib import Path
import re
import sys
import tempfile

FOLDER, END = "sources", "-sources.md"
ENTRY = re.compile(r"^(?:\d+\.|\[\d+\]|[-*]) ", re.M)
RELATIVE = re.compile(r"\]\((?!https?:|mailto:|#)")


class Fault(Exception):
    """The text and its list do not fit together; nothing was changed."""


def place(path):
    """Where the list of a text lies."""
    path = Path(path)
    return path.parent / FOLDER / (path.stem + END)


def link(name):
    return "[Source list](%s/%s%s)" % (FOLDER, name, END)


def section(text):
    """(start, end) of what stands under `## Sources`, or None. Headings inside code fences do not count."""
    at, fence, start = 0, False, None
    for line in text.splitlines(True):
        if re.match(r" {0,3}(```|~~~)", line):
            fence = not fence
        elif not fence and re.match(r"#{1,2} ", line):
            if start is not None:
                return start, at
            if line.rstrip() == "## Sources":
                start = at + len(line)
        at += len(line)
    return None if start is None else (start, len(text))


def title(text):
    found = re.search(r"^# (.+)$", re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S), re.M)
    return found[1].strip() if found else ""


def cut(text, name):
    """(text with the link, content of the list file), or None when it holds no list."""
    span = section(text)
    if span is None or not ENTRY.search(text[slice(*span)]):
        return None
    listed, rest = text[slice(*span)].strip("\n"), text[span[1]:]
    if RELATIVE.search(listed):
        raise Fault("%s: a source is linked relative to the text; write its path from the repository root" % name)
    head = "# Sources: %s\n\nThe source list of [%s.md](../%s.md).\n\n" % (title(text) or name, name, name)
    return text[:span[0]] + "\n" + link(name) + "\n" + ("\n" + rest if rest else ""), head + listed + "\n"


def paste(text, listed, name):
    """The whole text again. listed: the content of the list file."""
    span = section(text)
    if span is None or text[slice(*span)].strip() != link(name):
        raise Fault("%s: no link to its list under ## Sources" % name)
    first = re.match(r"# Sources: .*\n\n.*\n\n", listed)
    if not first or not ENTRY.search(listed):
        raise Fault("%s%s: not a source list" % (name, END))
    rest = text[span[1]:]
    return text[:span[0]] + "\n" + listed[first.end():].strip("\n") + "\n" + ("\n" + rest if rest else "")


def is_split(text, name):
    span = section(text)
    return span is not None and text[slice(*span)].strip() == link(name)


def whole(path, read=lambda path: path.read_text(encoding="utf-8")):
    """The text of a file with its list, wherever the list lies. read: another way to get a file, such as an old revision."""
    path = Path(path)
    text = read(path)
    return paste(text, read(place(path)), path.stem) if is_split(text, path.stem) else text


def save(path, text):
    mode = path.stat().st_mode & 0o777 if path.exists() else 0o664
    fd, name = tempfile.mkstemp(prefix=".sources-", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as out:
            out.write(text)
            os.fchmod(out.fileno(), mode)
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def split(path):
    """Move the list out. True when something changed."""
    path = Path(path)
    if path.parent.name == FOLDER:
        raise Fault("%s is a source list itself" % path)
    text = path.read_text(encoding="utf-8")
    parts = cut(text, path.stem)
    if parts is None:
        return False
    place(path).parent.mkdir(exist_ok=True)
    save(place(path), parts[1])
    save(path, parts[0])
    return True


def join(path):
    """Put the list back. True when something changed."""
    path = Path(path)
    text = whole(path)
    if text == path.read_text(encoding="utf-8"):
        return False
    save(path, text)
    place(path).unlink()
    if not any(place(path).parent.iterdir()):
        place(path).parent.rmdir()
    return True


def problems(paths):
    """What does not fit, one line each. A folder stands for the texts right in it and in its subfolders."""
    files = {f for p in map(Path, paths) for f in (p.rglob("*.md") if p.is_dir() else [p]) if ".git" not in f.parts}
    for file in sorted(files):
        if file.parent.name == FOLDER:
            text = file.parent.parent / (file.name[:-len(END)] + ".md")
            if not file.name.endswith(END) or not text.is_file():
                yield "%s: a list without its text" % file
            elif not is_split(text.read_text(encoding="utf-8"), text.stem):
                yield "%s: its text does not link to it" % file
            continue
        text = file.read_text(encoding="utf-8")
        if is_split(text, file.stem):
            try:
                whole(file)
            except (Fault, OSError) as fault:
                yield "%s: its list is missing or broken (%s)" % (file, type(fault).__name__)
        elif cut(text, file.stem):
            yield "%s: the list still stands in the text, run split" % file


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("split", "join", "show", "check"))
    ap.add_argument("paths", nargs="+", metavar="FILE")
    a = ap.parse_args()
    os.umask(0o002)
    if a.command == "check":
        found = list(problems(a.paths))
        print("\n".join(found) or "PASS")
        return bool(found)
    if a.command == "show":
        sys.stdout.write("".join(whole(p) for p in a.paths))
        return 0
    for p in a.paths:
        done = {"split": split, "join": join}[a.command](p)
        print("%s: %s" % (p, {"split": "list moved to " + str(place(p)), "join": "list is back in the text"}[a.command] if done else "nothing to do"))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (Fault, OSError, UnicodeError) as problem:
        sys.exit("HALT: %s" % problem)
