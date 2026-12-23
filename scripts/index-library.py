#!/usr/bin/env python3
"""Regenerate library/index-library.md + per-domain index-<domain>.md files.

Two-level browsable index, derived from the live filesystem. Never
hardcodes counts (R11). Run by the GitHub index workflow after library
changes or on its daily schedule. Zero LLM tokens -- pure file parsing.

Output:
  library/index-library.md            master: domain table + links
  library/<domain>/index-<domain>.md  per-domain: alphabetical topic list
"""

import calendar
import os
import re
import sys
from datetime import date, datetime, timezone

BRAIN_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIBRARY_DIR = os.path.join(BRAIN_ROOT, "library")


def is_topic_file(filepath):
    """A topic file: .md, not an anchor, not an index, not quarantine."""
    basename = os.path.basename(filepath)
    return (basename.endswith(".md")
            and not basename.startswith("anchor-")
            and not basename.startswith("index-")
            and "quarantine" not in basename)


def extract_anchor_description(domain, domain_path):
    """Extract the first paragraph after the ## Anchor heading."""
    anchor_file = os.path.join(domain_path, f"anchor-{domain}.md")
    if not os.path.exists(anchor_file):
        return ""
    try:
        with open(anchor_file, "r", encoding="ascii", errors="replace") as f:
            text = f.read()
    except Exception:
        return ""
    # Find ## Anchor, then grab the first non-empty paragraph after it
    match = re.search(r'^##\s+Anchor\s*$', text, re.MULTILINE)
    if not match:
        return ""
    after = text[match.end():]
    lines = after.strip().split("\n")
    para_lines = []
    for line in lines:
        if line.strip() == "":
            if para_lines:
                break
            continue
        if line.startswith("#"):
            break
        para_lines.append(line.strip())
    return " ".join(para_lines)


def extract_title_and_teaser(filepath):
    """Extract the H1 title, first sentence of body, and reviewed date
    from a topic file."""
    with open(filepath, "r", encoding="ascii", errors="replace") as f:
        # Review metadata must not disappear behind a fixed-size read limit.
        text = f.read()

    lines = text.split("\n")

    # Extract reviewed: date from frontmatter if present
    reviewed = None
    if lines and lines[0].strip() == "---":
        fm_end = None
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                fm_end = i
                break
        if fm_end is None:
            raise ValueError(f"{filepath}: unclosed topic frontmatter")
        for fm_line in lines[1:fm_end]:
            if fm_line.startswith("reviewed:"):
                if reviewed is not None:
                    raise ValueError(f"{filepath}: duplicate reviewed date")
                reviewed = fm_line.split(":", 1)[1].strip()
        lines = lines[fm_end + 1:]

    # Find H1 title
    title = ""
    body_start = 0
    for i, line in enumerate(lines):
        if line.startswith("# ") and not line.startswith("## "):
            title = line[2:].strip()
            body_start = i + 1
            break

    # Find first paragraph (non-empty, non-heading line after title)
    teaser = ""
    para_lines = []
    for line in lines[body_start:]:
        stripped = line.strip()
        if stripped == "":
            if para_lines:
                break
            continue
        if stripped.startswith("#"):
            break
        para_lines.append(stripped)

    if para_lines:
        teaser = " ".join(para_lines)
        # Truncate at first sentence boundary if reasonable, else ~400 chars
        if len(teaser) > 400:
            # Try to cut at a sentence boundary near 400 chars
            for i in range(300, min(500, len(teaser))):
                if teaser[i] in ".!?":
                    teaser = teaser[:i + 1]
                    break
            else:
                teaser = teaser[:400].rsplit(" ", 1)[0] + "..."

    return title, teaser, reviewed


def generate_domain_index(domain, domain_path, topics, reviewed_count=None):
    """Generate the per-domain index-<domain>.md file."""
    index_file = os.path.join(domain_path, f"index-{domain}.md")
    if reviewed_count is None:
        reviewed_count = sum(1 for _, _, _, rev in topics if rev)
    unreviewed_count = len(topics) - reviewed_count
    lines = []
    lines.append(f"# {domain.replace('-', ' ').title()} -- Topics")
    lines.append("")
    lines.append(f"{len(topics)} topics ({reviewed_count} reviewed, {unreviewed_count} unreviewed)."
                 f" Anchor: [anchor-{domain}.md](anchor-{domain}.md)")
    lines.append("")

    for topic_file, title, teaser, reviewed in topics:
        review_tag = f"[reviewed: {reviewed}]" if reviewed else "[reviewed: never]"
        if teaser:
            lines.append(f"- [{title}]({topic_file}) -- {review_tag} -- {teaser}")
        else:
            lines.append(f"- [{title}]({topic_file}) -- {review_tag}")
        lines.append("")

    with open(index_file, "w", encoding="ascii") as f:
        f.write("\n".join(lines) + "\n")

    return index_file


def count_reviews(topics, today):
    """Count ever-reviewed topics and the overdue subset as of a UTC date."""
    # Match library-publish.py:review_due; regression tests check parity.
    year, month = divmod(today.year * 12 + today.month - 1 - 6, 12)
    month += 1
    cutoff = date(year, month, min(today.day, calendar.monthrange(year, month)[1]))
    reviewed_count = overdue_count = 0
    for topic_file, title, teaser, reviewed in topics:
        if reviewed is None:
            continue
        value = reviewed
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                raise ValueError("format")
            stamp = date.fromisoformat(value)
        except ValueError:
            raise ValueError(f"{topic_file}: invalid reviewed date {reviewed!r}") from None
        if stamp > today:
            raise ValueError(f"{topic_file}: reviewed date is in the future")
        reviewed_count += 1
        overdue_count += stamp <= cutoff
    return reviewed_count, overdue_count


def main():
    if not os.path.isdir(LIBRARY_DIR):
        print(f"ERROR: library dir not found: {LIBRARY_DIR}", file=sys.stderr)
        sys.exit(1)

    domains = sorted([
        d for d in os.listdir(LIBRARY_DIR)
        if os.path.isdir(os.path.join(LIBRARY_DIR, d)) and d != "quarantine"
    ])

    total_topics = 0
    domain_data = []
    review_counts = {}
    now = datetime.now(timezone.utc)

    for domain in domains:
        domain_path = os.path.join(LIBRARY_DIR, domain)

        topic_files = sorted([
            f for f in os.listdir(domain_path)
            if is_topic_file(os.path.join(domain_path, f))
        ])

        topics = []
        for tf in topic_files:
            full_path = os.path.join(domain_path, tf)
            title, teaser, reviewed = extract_title_and_teaser(full_path)
            if not title:
                title = tf.replace(".md", "").replace("-", " ").title()
            topics.append((tf, title, teaser, reviewed))

        desc = extract_anchor_description(domain, domain_path)
        review_counts[domain] = count_reviews(topics, now.date())
        domain_data.append((domain, len(topics), desc, topics))
        total_topics += len(topics)

    # Generate per-domain indexes
    for domain, count, desc, topics in domain_data:
        domain_path = os.path.join(LIBRARY_DIR, domain)
        reviewed_count, _ = review_counts[domain]
        generate_domain_index(domain, domain_path, topics, reviewed_count=reviewed_count)

    # Generate master index
    total_reviewed = sum(rc for rc, _ in review_counts.values())
    total_overdue = sum(oc for _, oc in review_counts.values())
    total_unreviewed = total_topics - total_reviewed
    pct_reviewed = round(100 * total_reviewed / total_topics) if total_topics else 0

    master_lines = []
    master_lines.append("# Library Master Index")
    master_lines.append("")
    master_lines.append(
        f"**{total_topics} topics** across **{len(domains)} domains** -- "
        f"**{total_reviewed} reviewed** ({pct_reviewed}%), "
        f"**{total_unreviewed} unreviewed**, "
        f"**{total_overdue} overdue** (6+ months)."
    )
    ts = now.strftime("%Y-%m-%d %H:%M UTC")
    master_lines.append(f"Last updated: {ts} (auto-generated from the filesystem).")
    master_lines.append("")
    master_lines.append(
        "*A topic becomes **overdue** once 6 calendar months have passed since its last "
        "`reviewed:` date (UTC). Domains with the highest **Unreviewed** count are prioritized first.*"
    )
    master_lines.append("")
    master_lines.append("| Domain | Topics | Reviewed | Unreviewed | Description |")
    master_lines.append("|:--|--:|:--|--:|:--|")

    for domain, count, desc, topics in domain_data:
        short_desc = desc
        if not short_desc:
            short_desc = "(no anchor description)"
        link = f"[{domain}]({domain}/index-{domain}.md)"
        reviewed_count, overdue_count = review_counts[domain]
        unreviewed_count = count - reviewed_count
        master_lines.append(
            f"| {link} | {count} | {reviewed_count} ({overdue_count} overdue) | {unreviewed_count} | {short_desc} |"
        )

    master_lines.append("")

    master_file = os.path.join(LIBRARY_DIR, "index-library.md")
    content = "\n".join(master_lines) + "\n"
    previous = ""
    if os.path.exists(master_file):
        with open(master_file, "r", encoding="ascii") as f:
            previous = f.read()
    # Preserve the last material regeneration date on clock-only refreshes.
    stamp_line = r"^Last updated: [^\n]*\n"
    if re.sub(stamp_line, "", previous, count=1, flags=re.M) != re.sub(
            stamp_line, "", content, count=1, flags=re.M):
        with open(master_file, "w", encoding="ascii") as f:
            f.write(content)

    print(f"Index regenerated: {total_topics} topics across"
          f" {len(domains)} domains")
    print(f"Master: {master_file}")
    print(f"Domain indexes: {len(domains)} files written")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)