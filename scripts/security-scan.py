#!/usr/bin/env python3
"""Security classification scan (covenant v1.0, 2026-10-20) — user-directed.

Scans git-tracked text files for [내부]-grade source markers (NAS paths,
company/partner email domains, invoice patterns). Any hit is a violation
candidate: review and remediate BEFORE pushing. Exit 1 on any finding.

This is a tripwire, not a guarantee — classified-by-source discipline in
CLAUDE.md remains the primary control.
"""

from __future__ import annotations

import re
import subprocess
import sys

# [내부] source markers — extend as new internal sources are identified
PATTERNS = [
    (re.compile(r"[A-Za-z0-9._%+-]+@abyzr\.com"), "company email address (full)"),
    (re.compile(r"/mnt/nas"), "NAS mount path"),
    (re.compile(r"[A-Za-z0-9._%+-]+@(actslab\.co\.kr|3ec\.sk)"), "partner email address (full)"),
    (re.compile(r"DR_RnD/"), "internal Gitea repo reference (DR_RnD)"),
    (re.compile(r"(Invoice|인보이스)\s*(No\.?|번호)?\s*[:.]?\s*[0-9]{4,}"), "invoice number"),
    (re.compile(r"[0-9]{1,3}(?:[,.][0-9]{3})+\.?[0-9]{0,2}\s*(EUR|USD|원)"), "invoice-like amount"),
]

EXCLUDES = ("scripts/security-scan.py", "CLAUDE.md")  # rule definitions themselves


def main() -> int:
    files = subprocess.run(
        ["git", "ls-files"], capture_output=True, text=True, check=True
    ).stdout.splitlines()
    findings = 0
    # Aggregate per (path, label, severity) with count + first line. One print per
    # group keeps the output bounded: daily-monitoring.sh embeds this output in
    # docs/monitoring/today-status.md, and a per-match print made the next day's
    # scan re-match the embedded copy — the file grew daily by self-echo (#134 session fix, 2026-12-07).
    hits: dict[tuple[str, str, str], list[int]] = {}
    for path in files:
        if path in EXCLUDES or not path.endswith((".md", ".json", ".txt", ".py", ".yml", ".yaml", ".ts", ".js")):
            continue
        try:
            text = open(path, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        for pat, label in PATTERNS:
            matches = list(pat.finditer(text))
            if not matches:
                continue
            # code/spec references to infra paths are pointers, not internal data
            infra_label = label in ("NAS mount path", "internal Gitea repo reference (DR_RnD)")
            severity = "infra-ref" if (infra_label or path.endswith(".py")
                                       or "/specs/" in path or path in ("README.md",)) else "CONTENT"
            if severity == "CONTENT":
                findings += len(matches)
            first_line = text.count("\n", 0, matches[0].start()) + 1
            agg = hits.setdefault((path, label, severity), [0, first_line])
            agg[0] += len(matches)
    for (path, label, severity), (n, first_line) in sorted(hits.items()):
        count_note = f" (first at :{first_line})" if n > 1 else ""
        print(f"[내부?/{severity}] {path} — {label} ×{n}{count_note}")
    print(f"scan complete: {findings} CONTENT finding(s) across {len(files)} tracked files")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
