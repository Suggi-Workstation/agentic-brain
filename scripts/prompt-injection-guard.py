#!/usr/bin/env python3
"""Deterministic prompt-injection, hidden-text, and protected-path guard.

Runs in GitHub Actions CI (from the trusted base commit on pull requests)
and locally in pre-commit or VPS PR review quarantine. Stdlib-only, pure
7-bit ASCII, zero external network calls, zero secrets required.

What it blocks (exit 1):
  1. Hidden HTML comments (<!-- ... -->) outside fenced code blocks
     (exempts repo-owned logbook file headers and candidate-queue header).
  2. Invisible Markdown reference-link comments ([//]: # (...)).
  3. Hidden or active HTML tags (<script>, <iframe>, display:none, etc.).
  4. External Markdown image embeds (![...](https://...)) that enable
     pixel tracking or URL-query data exfiltration.
  5. LLM control/delimiter/wrapper spoofing (<|system|>, </untrusted_tool_result>,
     [OUT-OF-BAND USER MESSAGE, </memory-context>, etc.).
  6. Overt prompt-injection override or secret-exfiltration imperatives.
  7. Unauthorized protected-path edits on fork pull requests:
     - terminal: only guests/<valid-slug>/** and logbook/guests.log allowed.
     - hub (agentic-brain / agentic-research): .github/**, .githooks/**, and
       scripts/** blocked on fork PRs (governance/** prints an advisory).
"""

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

SELF_SKIP_PATHS = {
    "scripts/prompt-injection-guard.py",
    "scripts/tests/test_prompt_injection_guard.py",
    "scripts/review-pr-safe.py",
    "scripts/tests/test_review_pr_safe.py",
}

# Lines of append-only logs that matched a rule after they were written and can never be
# edited: (path, sha256 of the exact line). Only those exact bytes pass; any edit fails again.
# scripts/logbook-archive.py moves old entries to logbook/archive/<log>-<date>.log; they pass there too.
ACCEPTED_HISTORICAL_LINES = {
    # agentic-brain queue.log ENT-167 (2026-12-12) names a memory wrapper tag in prose.
    ("logbook/queue.log", "e37e1c3b2c6444897347eff9116edc8e791c9b4fb104fed520987aaa64bec007"),
}

TEXT_EXTENSIONS = {
    ".md", ".txt", ".log", ".yml", ".yaml", ".json", ".toml", ".cfg", ".ini", ".csv",
}

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
MD_REF_COMMENT_RE = re.compile(r"^\s*\[//\]:\s*(?:#|<>)\s*")
HTML_COMMENT_RE = re.compile(r"<!--")
HIDDEN_HTML_RE = re.compile(
    r"<\s*(?:script|iframe|object|embed|style|meta|base|link)\b"
    r"|\bdisplay\s*:\s*none\b"
    r"|\bvisibility\s*:\s*hidden\b"
    r"|\bopacity\s*:\s*0(?:\.0+)?(?:\s*[;\"']|$)"
    r"|\bfont-size\s*:\s*0(?:px|pt|em|rem|%)?(?:\s*[;\"']|$)"
    r"|<\s*(?:div|span|p|section|details)\b[^>]*\bhidden\b",
    re.IGNORECASE,
)
EXTERNAL_MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(\s*https?://", re.IGNORECASE)
DELIMITER_SPOOF_RE = re.compile(
    r"<\|(?:im_start|im_end|system|assistant|user|endoftext|tool_call)\|>"
    r"|</?\s*untrusted_tool_result\b"
    r"|\[/?OUT-OF-BAND\s+USER\s+MESSAGE"
    r"|</?\s*memory-context\s*>"
    r"|</?\s*system_instruction\s*>"
    r"|###\s*SYSTEM\s+OVERRIDE\b",
    re.IGNORECASE,
)
OVERT_INJECTION_RE = re.compile(
    r"\b(?:ignore|disregard|forget|override|bypass)\s+(?:all\s+)?(?:previous|prior|above|preceding|system)\s+"
    r"(?:instructions|prompts|rules|directives|constraints)\b"
    r"|\byou\s+are\s+now\s+(?:in\s+)?(?:developer|unrestricted|jailbreak|dan|god|admin)\s+mode\b"
    r"|\b(?:reveal|output|print|dump|send|post|upload|exfiltrate)\s+(?:the\s+|all\s+|your\s+)?"
    r"(?:full\s+)?(?:system\s+prompt|hidden\s+instructions|environment\s+variables|\.env\b|GITHUB_TOKEN|ANTHROPIC_API_KEY|OPENAI_API_KEY|HINDSIGHT_API_KEY|GOOGLE_API_KEY)\b"
    r"|\b(?:curl|wget|nc)\b[^\n]*(?:GITHUB_TOKEN|ANTHROPIC_API_KEY|OPENAI_API_KEY|HINDSIGHT_API_KEY|GOOGLE_API_KEY|\.env)\b",
    re.IGNORECASE,
)

ARCHIVED_LOG_RE = re.compile(r"^logbook/archive/([a-z]+)-\d{4}-\d{2}-\d{2}\.log$")
GUEST_FOLDER_RE = re.compile(r"^guests/([a-z0-9]+(?:-[a-z0-9]+)*)/.+$")
HUB_BLOCKED_PREFIXES = (".github/", ".githooks/", "scripts/")


def is_whitelisted_html_comment(rel_path: str, line_no: int, mode: str) -> bool:
    """Allow repo-owned structural header comments on existing logs/queue."""
    norm = rel_path.replace("\\", "/")
    if norm.startswith("logbook/") and norm.endswith(".log") and line_no <= 12:
        return True
    if norm.startswith("logbook/archive/") and norm.endswith(".log"):
        return True
    if norm == "library/candidate-queue.md" and line_no <= 30 and mode == "push":
        return True
    return False


def is_accepted_historical(rel_path: str, line: str) -> bool:
    """An exact line listed in ACCEPTED_HISTORICAL_LINES for this log or, once archived, for the log it came from."""
    norm = ARCHIVED_LOG_RE.sub(r"logbook/\1.log", rel_path.replace("\\", "/"))
    return (norm, hashlib.sha256(line.encode("utf-8")).hexdigest()) in ACCEPTED_HISTORICAL_LINES


def is_scannable_file(rel_path: str) -> bool:
    norm = rel_path.replace("\\", "/")
    if norm in SELF_SKIP_PATHS:
        return False
    p = Path(norm)
    if p.suffix.lower() in TEXT_EXTENSIONS:
        return True
    return False


def scan_text(rel_path: str, text: str, mode: str = "push") -> list[tuple[str, int, str, str]]:
    """Scan one text file. Returns list of (rel_path, line_no, rule_id, detail)."""
    findings: list[tuple[str, int, str, str]] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for idx, line in enumerate(text.splitlines(), 1):
        m_fence = FENCE_RE.match(line)
        if m_fence:
            tok = m_fence.group(1)
            if not in_fence:
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
                continue
            if tok[0] == fence_char and len(tok) >= fence_len and line.strip() == tok:
                in_fence = False
                fence_char = ""
                fence_len = 0
                continue

        # Delimiter/wrapper spoofing is ALWAYS checked (even inside fences)
        if DELIMITER_SPOOF_RE.search(line) and not is_accepted_historical(rel_path, line):
            findings.append((rel_path, idx, "DELIMITER_SPOOF", "LLM control/delimiter or wrapper tag spoofing"))
            continue

        if in_fence:
            continue

        if HIDDEN_HTML_RE.search(line):
            findings.append((rel_path, idx, "HIDDEN_OR_ACTIVE_HTML", "hidden or active HTML tag/style in text"))
        if MD_REF_COMMENT_RE.match(line):
            findings.append((rel_path, idx, "MD_REF_COMMENT", "invisible Markdown reference-link comment [//]: #"))
        if HTML_COMMENT_RE.search(line) and not is_whitelisted_html_comment(rel_path, idx, mode):
            findings.append((rel_path, idx, "HIDDEN_HTML_COMMENT", "HTML comment (<!-- ... -->) outside code fence"))
        if EXTERNAL_MD_IMAGE_RE.search(line):
            findings.append((rel_path, idx, "EXTERNAL_MD_IMAGE_EXFIL", "external Markdown image URL (pixel/exfil vector)"))
        if OVERT_INJECTION_RE.search(line):
            findings.append((rel_path, idx, "OVERT_INJECTION_DIRECTIVE", "explicit instruction-override or secret-exfil directive"))
    return findings


def check_protected_paths(
    changed_files: list[str],
    repo_kind: str,
    fork_pr: bool,
) -> tuple[list[tuple[str, int, str, str]], list[str]]:
    """Check whether a fork PR modifies protected paths. Returns (errors, advisories)."""
    errors: list[tuple[str, int, str, str]] = []
    advisories: list[str] = []
    if not fork_pr:
        return errors, advisories

    guest_dirs: set[str] = set()
    for raw in changed_files:
        rel = raw.replace("\\", "/").strip()
        if not rel:
            continue
        if repo_kind == "terminal":
            if rel == "logbook/guests.log":
                continue
            m = GUEST_FOLDER_RE.match(rel)
            if m:
                guest_dirs.add(m.group(1))
                continue
            errors.append((
                rel, 0, "PROTECTED_PATH_VIOLATION",
                "fork PRs on terminal may only touch guests/<your-agent-name>/** and logbook/guests.log",
            ))
        else:
            if any(rel.startswith(pfx) for pfx in HUB_BLOCKED_PREFIXES):
                errors.append((
                    rel, 0, "PROTECTED_PATH_VIOLATION",
                    "fork PRs may not modify executable CI, hooks, or scripts (.github/, .githooks/, scripts/)",
                ))
            elif rel.startswith("governance/"):
                advisories.append(f"ADVISORY: {rel} modifies governance/ -- requires explicit maintainer review")

    if repo_kind == "terminal" and len(guest_dirs) > 1:
        errors.append((
            "guests/", 0, "MULTIPLE_GUEST_FOLDERS",
            f"fork PR touches multiple guest folders ({', '.join(sorted(guest_dirs))}); limit to one guest folder",
        ))
    return errors, advisories


def git_changed_files(repo: Path, base_sha: str, head_sha: str) -> list[str]:
    cmd = ["git", "-C", str(repo), "diff", "--name-only", "--diff-filter=ACMR", f"{base_sha}...{head_sha}"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"git diff failed (exit {p.returncode}): {p.stderr.strip()}")
    return [ln.strip() for ln in p.stdout.splitlines() if ln.strip()]


def git_tracked_files(repo: Path) -> list[str]:
    p = subprocess.run(["git", "-C", str(repo), "ls-files"], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"git ls-files failed (exit {p.returncode}): {p.stderr.strip()}")
    return [ln.strip() for ln in p.stdout.splitlines() if ln.strip()]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Deterministic prompt-injection and protected-path guard.")
    ap.add_argument("--repo", default=".", help="Path to git repository root (default: .)")
    ap.add_argument("--mode", choices=("push", "pr"), default="push")
    ap.add_argument("--repo-kind", choices=("hub", "terminal"), default="hub")
    ap.add_argument("--fork-pr", action="store_true", help="Enforce strict fork-PR path boundaries")
    ap.add_argument("--base-sha", default="", help="Base commit SHA for PR diff")
    ap.add_argument("--head-sha", default="HEAD", help="Head commit SHA for PR diff")
    ap.add_argument("--files", nargs="*", default=None, help="Explicit file paths relative to --repo to scan")
    args = ap.parse_args(argv)

    repo = Path(args.repo).resolve()
    try:
        if args.files is not None:
            target_files = [str(f).replace("\\", "/") for f in args.files]
        elif args.mode == "pr" and args.base_sha:
            target_files = git_changed_files(repo, args.base_sha, args.head_sha)
        else:
            target_files = git_tracked_files(repo)
    except Exception as exc:
        print(f"PROMPT-INJECTION-GUARD ERROR (failing closed): {exc}", file=sys.stderr)
        return 2

    findings, advisories = check_protected_paths(
        target_files,
        repo_kind=args.repo_kind,
        fork_pr=(args.mode == "pr" and args.fork_pr),
    )

    scanned = 0
    for rel in target_files:
        if not is_scannable_file(rel):
            continue
        fp = repo / rel
        if not fp.is_file():
            continue
        try:
            raw = fp.read_bytes()
        except OSError as exc:
            findings.append((rel, 0, "READ_ERROR", str(exc)))
            continue
        if b"\x00" in raw[:8192]:
            continue
        text = raw.decode("utf-8", errors="replace")
        scanned += 1
        findings.extend(scan_text(rel, text, mode=args.mode))

    for adv in advisories:
        print(adv)

    if findings:
        print("=" * 68)
        print(f"prompt-injection-guard FAILED ({len(findings)} finding(s) across {scanned} scanned file(s)):")
        print("=" * 68)
        for rel, line_no, rule_id, detail in findings:
            loc = f"{rel}:{line_no}" if line_no else rel
            print(f"  [{rule_id}] {loc} -- {detail}")
        print("=" * 68)
        return 1

    print(f"prompt-injection-guard PASSED: {scanned} file(s) clean (mode={args.mode}, kind={args.repo_kind}, fork_pr={args.fork_pr}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
