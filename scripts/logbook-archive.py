#!/usr/bin/env python3
"""Keep the logs in logbook/ in order, newest entry first, and move the oldest entries of an overlong log
to logbook/archive/<name>-<date>.log.

Run by .github/workflows/logbook-archive.yml on push to main, or by hand from the repository root.
Skips commits tagged with [archive] to prevent infinite loops.

Entries go by their number (## [ENT-NNN]), never by their place in the file: an entry that somebody added
at the bottom is put where it belongs and is not taken for the oldest. Over MAX_LINES the oldest entries
move out until TARGET_LINES are left. An entry is never split or changed, the newest one always stays, and
the comment at the top of the file stays as it is.
"""
import os
import re
import sys
from datetime import datetime, timezone

MAX_LINES = 500
TARGET_LINES = 400  # Cut enough to leave headroom for normal operation
LOGBOOK_DIR = "logbook"
ARCHIVE_DIR = "logbook/archive"
ENTRY = re.compile(r"^## \[ENT-(\d+)\]", re.M)
APPENDED = re.compile(r"^<!-- Appended [^\n]* -->\n", re.M)  # older archives mark their later parts so


def split(text):
    """(what stands above the first entry, [(number, entry), ...]) in the order of the file."""
    heads = list(ENTRY.finditer(text))
    ends = [m.start() for m in heads[1:]] + [len(text)]
    return (text[:heads[0].start()] if heads else text,
            [(int(m[1]), text[m.start():end].strip("\n") + "\n") for m, end in zip(heads, ends)])


def join(top, entries):
    """The file: its top, then the entries, newest first, one blank line between two."""
    ordered = [text for _, text in sorted(entries, key=lambda entry: -entry[0])]
    return (top.rstrip("\n") + "\n\n" if top.strip() else "") + "\n".join(ordered)


def lines(text):
    return text.count("\n")


def archive(name, entries, first_kept, now):
    """Put the entries into the archive of the day, together with those that are there already."""
    path = os.path.join(ARCHIVE_DIR, f"{name}-{now:%Y-%m-%d}.log")
    if os.path.exists(path):
        with open(path, encoding="ascii") as f:
            entries = entries + split(APPENDED.sub("", f.read()))[1]
    numbers = [number for number, _ in entries]
    top = (f"<!-- {name}.log archive -- ENT-{min(numbers):03d} to ENT-{max(numbers):03d}, newest first\n"
           f"     Moved from active log on {now:%Y-%m-%d %H:%M} UTC\n"
           f"     Active log continues from ENT-{first_kept:03d} onward.\n"
           "     See logbook/protocol.md for full spec.\n-->\n")
    os.makedirs(ARCHIVE_DIR, exist_ok=True)
    with open(path, "w", encoding="ascii") as f:
        f.write(join(top, entries))
    return os.path.basename(path)


def process_log(path):
    """Order one log and archive its oldest entries if it is too long; True when the file changed."""
    with open(path, encoding="ascii") as f:
        before = f.read()
    top, entries = split(before)
    if not entries:
        print(f"  {path}: no entries -- OK")
        return False
    entries.sort(key=lambda entry: -entry[0])
    kept, moved = entries, []
    if lines(join(top, entries)) > MAX_LINES:
        count = 1
        while count < len(entries) and lines(join(top, entries[:count + 1])) <= TARGET_LINES:
            count += 1
        kept, moved = entries[:count], entries[count:]
    after = join(top, kept)
    if after == before:
        print(f"  {path}: {lines(before)} lines -- OK (limit {MAX_LINES})")
        return False
    note = "put in order, newest first"
    if moved:
        # The archive is written first: a crash in between leaves an entry twice, never nowhere.
        to = archive(os.path.basename(path)[:-len(".log")], moved, kept[-1][0], datetime.now(timezone.utc))
        note = f"archived {len(moved)} oldest entries to {to}"
    with open(path, "w", encoding="ascii") as f:
        f.write(after)
    print(f"  {path}: {lines(before)} -> {lines(after)} lines ({note})")
    return True


def main():
    logs = sorted(f for f in os.listdir(LOGBOOK_DIR) if f.endswith(".log"))
    changed = [log for log in logs if process_log(os.path.join(LOGBOOK_DIR, log))]
    if not changed:
        print("All log files are in order and within limits.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
