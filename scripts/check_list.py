#!/usr/bin/env python3
"""Check README.md before anything is merged.

1. The company fraud-warning table is correctly formatted, alphabetical,
   has no duplicates and links only to https pages (no social media or
   link shorteners).
2. No Indian mobile numbers appear anywhere in the README: we never
   publish individuals' phone numbers (scammers use stolen ones).

Prints one clear message per problem. Uses only the Python standard library.
"""

import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

README = Path(__file__).resolve().parent.parent / "README.md"

HEADER = "| Company | What the company says | Official warning |"
SEPARATOR = "|---|---|---|"
BANNED_DOMAINS = {
    "linkedin.com", "facebook.com", "instagram.com", "x.com", "twitter.com",
    "youtube.com", "youtu.be", "t.me", "telegram.me", "wa.me", "whatsapp.com",
    "bit.ly", "tinyurl.com", "t.co", "lnkd.in", "medium.com", "blogspot.com",
}
LINK_RE = re.compile(r"^\[Read warning\]\((https://[^\s)]+)\)$")
# Indian mobile numbers: optional +91 / 0, then 10 digits starting 6-9.
MOBILE_RE = re.compile(r"(?<![\d/=.-])(?:\+91[\s-]?|0)?[6-9]\d{4}[\s-]?\d{5}(?![\d])")


def domain_is_banned(host: str) -> bool:
    host = host.lower()
    return any(host == d or host.endswith("." + d) for d in BANNED_DOMAINS)


def check(text: str) -> tuple[list[str], int]:
    errors: list[str] = []
    lines = text.splitlines()

    for n, line in enumerate(lines, start=1):
        # Ignore URLs, which can contain long digit runs.
        without_urls = re.sub(r"https?://\S+", "", line)
        if MOBILE_RE.search(without_urls):
            errors.append(f"Line {n}: looks like a phone number. We never publish individuals' numbers; report them to Chakshu or cybercrime.gov.in instead.")

    try:
        start = next(i for i, l in enumerate(lines) if l.strip() == "<!-- list:start -->")
        end = next(i for i, l in enumerate(lines) if l.strip() == "<!-- list:end -->")
    except StopIteration:
        return errors + ["README.md must keep the `<!-- list:start -->` and `<!-- list:end -->` lines."], 0

    seen: dict[str, int] = {}
    previous = None
    count = 0
    for i in range(start + 1, end):
        n = i + 1
        line = lines[i].rstrip()
        if not line.strip() or line in (HEADER, SEPARATOR):
            continue
        if not (line.startswith("|") and line.endswith("|")):
            errors.append(f"Line {n}: only table rows are allowed inside the company list.")
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 3:
            errors.append(f"Line {n}: expected 3 columns (Company | What the company says | Official warning), found {len(cells)}.")
            continue
        name, says, link = cells
        count += 1
        if not name:
            errors.append(f"Line {n}: company name is empty.")
        if not says:
            errors.append(f"Line {n}: 'What the company says' is empty.")
        m = LINK_RE.match(link)
        if not m:
            errors.append(f"Line {n}: the link must look like [Read warning](https://company.com/fraud-alert).")
        else:
            url = urlparse(m.group(1))
            if not url.netloc:
                errors.append(f"Line {n}: the link has no website address.")
            elif domain_is_banned(url.netloc):
                errors.append(f"Line {n}: {url.netloc} is not allowed. Link to the warning on the company's own website.")
            if "utm_" in url.query:
                errors.append(f"Line {n}: remove tracking parameters (utm_...) from the link.")
        key = name.casefold()
        if key in seen:
            errors.append(f"Line {n}: '{name}' is already listed on line {seen[key]}.")
        else:
            seen[key] = n
        if previous is not None and key < previous.casefold():
            errors.append(f"Line {n}: '{name}' should come before '{previous}' (keep the list alphabetical).")
        previous = name

    if count == 0:
        errors.append("The company list is empty.")
    return errors, count


def main() -> int:
    errors, count = check(README.read_text(encoding="utf-8"))
    if errors:
        print(f"Found {len(errors)} problem(s) in README.md:\n")
        for e in errors:
            print(f"  ✗ {e}")
            m = re.match(r"Line (\d+): (.*)", e)
            if os.environ.get("GITHUB_ACTIONS") and m:
                print(f"::error file=README.md,line={m.group(1)}::{m.group(2)}")
        print("\nSee CONTRIBUTING.md for the rules and exact format.")
        return 1
    print(f"README.md looks good: {count} company warnings checked, no phone numbers found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
