#!/usr/bin/env python3
"""Check a Library topic draft against the measurable rules of governance/template-library.md.

usage: library-check.py [--strong] [--review OLD] [--brain DIR] DRAFT

The limits are read from the template, never kept here. Prints one PASS, FAIL or NOTE line per rule and exits 1 on
a FAIL. A review names the captured original with --review. Only the share of long sentences can be carried
forward from the old text. Final length, authority, citation and source bounds are the same in both roles.
It cannot judge whether a source supports a claim: that stays the reader's work. With --strong it only lists the
cited sentences whose wording is absolute (must, only, always, because ...), in a review those new or changed, for
comparison with their sources.
"""
import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sources  # noqa: E402  (a published topic keeps its list in a file beside it)

FIELDS = ("name", "id", "tier", "domain", "author", "tags", "links")
STOP = r"(?<!al\.)(?<!vs\.)(?<!e\.g\.)(?<!i\.e\.)(?<!U\.S\.)(?<!U\.K\.)(?<!No\.)(?<!pp\.)(?<!Dr\.)"

STRONG = re.compile(r"\b(must|requires?|required|mandatory|mandates?|always|never|only|every|all|any|none|no longer|cannot|eliminat\w+|"
                    r"prov(?:es?|ed|en)|demonstrat\w+|establish\w*|guarantee\w*|ensur\w+|inevitabl\w+|necessar\w+|because|causes?|"
                    r"caused|drives?|driven|fails? to|entirely|exactly|virtually|creates?|prevents?)\b", re.I)


def limits(template):
    flat = re.sub(r"\s+", " ", template)

    def number(pattern):
        found = re.search(pattern, flat)
        if not found:
            raise SystemExit("HALT: the template no longer states a limit: " + pattern)
        return [int(n) for n in found.groups()]
    floors = {m[1]: int(m[2]) for m in re.finditer(r"(?m)^- `## (\w+)[^`]*` \(>= (\d+) words", template)}
    if list(floors) != ["Background", "Core", "Evidence", "Implications"]:
        raise SystemExit("HALT: check the mandatory section names and word floors in the template")
    return {"sections": floors,
            "body": number(r"Body length: (\d+) to (\d+) words"),
            "long": number(r"at most (\d+) percent of sentences run over (\d+) words"),
            "sources": number(r"Final list: (\d+) to (\d+) distinct sources\. At least (\d+) must be `\[high\]`")}


def prose(body):
    """Paragraphs and list items without headings, tables, code and citation marks."""
    body = re.sub(r"(?ms)^```.*?^```", "", body)
    parts = re.split(r"\n\s*\n|\n(?=\s*- |\s*\d+\. )", body)
    parts = [re.sub(r"\s+", " ", p).strip() for p in parts if not p.lstrip().startswith(("#", "|"))]
    return [re.sub(r"(\[\d+\])+", "", p).replace("**", "") for p in parts if p]


def reading(main, size):
    """(words, average words of a sentence, percent of sentences over size words)"""
    parts = prose(main)
    lens = [len(s.split()) for p in parts for s in re.split(r"(?<=[.!?])" + STOP + r"\s+(?=[\"'(*_`A-Z0-9])", p)]
    lens = [n for n in lens if n > 2] or [0]
    return sum(len(p.split()) for p in parts), sum(lens) / len(lens), 100 * sum(n > size for n in lens) / len(lens)


def before_sources(text):
    return re.split(r"(?m)^## Sources\s*$", re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S))[0]


def sentences(topic):
    """The sentences before Sources, without headings and code."""
    body = re.sub(r"(?ms)^```.*?^```", "", before_sources(topic))
    parts = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n|\n(?=\s*- |\s*\d+\. )", body)]
    return [s for p in parts if p and not p.startswith("#") for s in re.split(r"(?<=[.!?])" + STOP + r"\s+(?=[\"'(*_`A-Z0-9])", p)]


def bare(sentence):
    """A sentence without its citation numbers, which a review may renumber."""
    return re.sub(r"\[\d+\]", "", sentence)


def strong(text, old=None):
    """Cited sentences with absolute wording; with old, only those the old topic does not contain."""
    known = {bare(s) for s in sentences(old)} if old else set()
    return [s for s in sentences(text) if bare(s) != s and STRONG.search(s) and bare(s) not in known]


def check(text, template, brain, old=None):
    """[(result, message)] for one draft; old is the topic before a review."""
    lim, out, review = limits(template), [], old is not None

    def rule(ok, message, soft=False):
        out.append(("PASS" if ok else "NOTE" if soft else "FAIL", message))

    bad = sorted({c for c in text if ord(c) > 126 or (ord(c) < 32 and c != "\n")})
    rule(not bad and text.endswith("\n"), "plain ASCII with a final newline" + (": found %s" % [hex(ord(c)) for c in bad] if bad else ""))
    head = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = dict(l.split(":", 1) for l in head[1].splitlines() if ":" in l) if head else {}
    missing = [f for f in FIELDS if not meta.get(f, "").strip()]
    rule(not missing, "creation fields present" + (": missing %s" % missing if missing else ""))
    body = text[head.end():] if head else text
    cut = list(re.finditer(r"(?m)^## (.+)$", re.sub(r"(?ms)^```.*?^```", lambda m: re.sub(r"[^\n]", " ", m[0]), body)))
    names = [m[1].strip() for m in cut]
    sections = {n: body[m.end():(cut[i + 1].start() if i + 1 < len(cut) else len(body))] for i, (n, m) in enumerate(zip(names, cut))}
    order = []
    for name, floor in lim["sections"].items():
        matches = [n for n in names if n.partition(" ")[0] == name or
                   (name == "Evidence" and n.startswith("Empirical Support"))]
        hit = matches[0] if matches else None
        words = sum(len(p.split()) for p in prose(sections[hit])) if hit else 0
        order.append(names.index(hit) if hit else -1)
        rule(words >= floor, "%s: %d words, at least %d" % (hit or name + " (heading missing)", words, floor))
    rule(len(names) == len(set(names)) and order == sorted(order) and names[-2:] == ["Sources", "See Also"],
         "section order, distinct headings, Sources and See Also last")

    main = body[:cut[names.index("Sources")].start()] if "Sources" in names else body
    (low, high), (share, size) = lim["body"], lim["long"]
    words, average, over = reading(main, size)
    if review:
        was = reading(before_sources(old), size)
        share = max(share, was[2])
    rule(low <= words <= high, "body length: %d words, %d to %d" % (words, low, high))
    rule(over <= share, "sentences: %.0f words on average, %.0f percent run over %d words, at most %.0f percent"
         % (average, over, size, share))

    if review:
        before, now = [bare(s) for s in sentences(old)], {bare(s) for s in sentences(text)}
        kept = 100 * sum(s in now for s in before) / max(1, len(before))
        rule(kept >= 50, "old text: %.0f percent of %d sentences kept" % (kept, len(before)) +
             ("" if kept >= 50 else "; go through the old topic section by section, put back what is right and useful, name in the log what you dropped and why"),
             soft=True)

    entries = re.findall(r"(?ms)^(\d+)\.[ \t]+(.*?)(?=^\d+\.[ \t]+|\Z)", sections.get("Sources", ""))
    listed = [int(n) for n, _ in entries]
    cited = {int(n) for n in re.findall(r"\[(\d+)\]", re.sub(r"(?ms)^```.*?^```", "", main))}
    rule(listed == list(range(1, len(listed) + 1)) and cited <= set(listed), "citations resolve" +
         (": not listed %s" % sorted(cited - set(listed)) if cited - set(listed) else ""))
    unused = sorted(set(listed) - cited)
    rule(not unused, "every source is cited" + (": never cited %s" % unused if unused else ""))
    floor, cap, top = lim["sources"]
    rating = re.compile(r"\[(high|medium|low)\]")
    marks = [rating.findall(entry) for _, entry in entries]
    works = {" ".join(rating.sub("", entry).casefold().split()) for _, entry in entries}
    high_count = marks.count(["high"])
    rule(floor <= len(entries) <= cap and high_count >= top and all(len(m) == 1 for m in marks),
         "sources: %d listed, %d high; %d to %d with at least %d high and one rating each" %
         (len(entries), high_count, floor, cap, top))
    rule("" not in works and len(works) == len(entries), "sources have distinct, nonempty entries")
    links = [l.strip() for l in meta.get("links", "").strip(" []").split(",") if l.strip()]
    paths = sorted(set(links) | set(re.findall(r"`((?:library|research|governance|reflections)/[\w./-]+\.md)`", sections.get("See Also", ""))))
    gone = [p for p in paths if not (pathlib.Path(brain) / p).is_file()]
    rule(bool(paths) and not gone, "cross-references exist: %d" % len(paths) + (", missing %s" % gone if gone else ""))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft")
    ap.add_argument("--review", metavar="OLD")
    ap.add_argument("--strong", action="store_true")
    ap.add_argument("--brain", default=str(pathlib.Path(__file__).resolve().parent.parent))
    a = ap.parse_args()
    template = (pathlib.Path(a.brain) / "governance/template-library.md").read_text(encoding="utf-8")
    old = sources.whole(a.review) if a.review else None
    if a.strong:
        found = strong(sources.whole(a.draft), old)
        print("%d cited sentences with absolute wording. Does the source say it as strongly?" % len(found))
        for sentence in found:
            print("-", " ".join(sorted({m[0].lower() for m in STRONG.finditer(sentence)})).upper(), "|", sentence)
        return
    rows = check(sources.whole(a.draft), template, a.brain, old)
    for result, message in rows:
        print(result, message)
    sys.exit(any(r == "FAIL" for r, _ in rows))


if __name__ == "__main__":
    main()
