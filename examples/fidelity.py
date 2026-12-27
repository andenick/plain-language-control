#!/usr/bin/env python3
"""Flag potential information loss in a pair of UTF-8 drafts. Never edits files."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

# Protect code and quoted material verbatim. Preserve counts as well as values.
PATTERNS = {
    "literal": re.compile(r'```[\s\S]*?```|`[^`\n]+`|“[^”]*”|"[^"\n]*"'),
    "number": re.compile(r"(?<![\w.])[−+-]?[$€£]?\d+(?:,\d{3})*(?:\.\d+)?%?"),
    "condition": re.compile(r"\b(?:unless|until|except|only if|if|never|not|no|without|cannot)\b"
                            r"|n['’]t\b", re.I),
}


def review(original, revision, required=()):
    if not original.strip() or not revision.strip():
        raise ValueError("Two nonempty drafts are required")
    issues = []
    for name, pattern in PATTERNS.items():
        def tokens(text):
            values = pattern.findall(text)
            return Counter(t.casefold() if name == "condition" else t for t in values)
        before, after = tokens(original), tokens(revision)
        if before != after:
            issues.append(name)
    for phrase in required:
        pattern = re.compile(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", re.I)
        matches = pattern.findall(original)
        if not phrase.strip() or not matches:
            raise ValueError("Required phrase missing from original")
        if len(matches) != len(pattern.findall(revision)):
            issues.append("required phrase")
    return sorted(set(issues))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revision", type=Path)
    parser.add_argument("--keep", action="append", default=[], help="exact phrase to preserve")
    args = parser.parse_args()
    try:
        flags = review(args.original.read_text(encoding="utf-8"),
                       args.revision.read_text(encoding="utf-8"), args.keep)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps({"flags": flags, "human_review_required": True}))
    return int(bool(flags))


if __name__ == "__main__":
    raise SystemExit(main())
