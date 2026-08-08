#!/usr/bin/env python3
"""Parse the Commission's Code of Practice signatory table into signatories.json.

Standard library only. Input is the saved page snapshot, so this re-runs offline
and gives the same answer as on the access date.

Usage:  python3 parse_signatories.py signatory_page_2026-08-05.html

AI disclosure: parts of this script were artificially generated with AI assistance,
from a model made by Anthropic, and reviewed by the author. Errors in code do not announce themselves
the way errors in prose do: a wrong constant or a mis-set filter still returns a
clean number. That is the reason the data ships with the script. Re-run it and
check the arithmetic rather than taking either party's word for it.
"""
import collections
import html
import json
import re
import sys

TARGETS = [
    "OpenAI", "Anthropic", "Google", "Microsoft", "Meta", "Mistral", "Cohere",
    "Aleph Alpha", "Adobe", "Canva", "Black Forest", "Synthesia", "Stability",
    "ElevenLabs",
]


def parse(path):
    src = open(path, encoding="utf-8").read()
    tbody = src[src.find('<tbody class="ecl-table__body">'):]
    tbody = tbody[:tbody.find("</tbody>")]
    rows = re.findall(r'(?s)<tr class="ecl-table__row">(.*?)</tr>', tbody)
    s1, s2 = [], []
    for row in rows:
        cells = re.findall(r"(?s)<td[^>]*>(.*?)</td>", row)
        vals = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in cells]
        if len(vals) > 0 and vals[0]:
            s1.append(vals[0])
        if len(vals) > 1 and vals[1]:
            s2.append(vals[1])
    # the page states its own totals in a paragraph above the table
    stated = re.search(
        r"Section 1 signatories</strong>:\s*(\d+).*?Section 2 signatories</strong>:\s*(\d+)",
        src, re.S)
    return s1, s2, (int(stated.group(1)), int(stated.group(2))) if stated else (None, None)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "signatory_page_2026-08-05.html"
    s1, s2, stated = parse(path)
    print(f"section 1: {len(s1)} rows parsed, {len(set(s1))} unique, page states {stated[0]}")
    print(f"section 2: {len(s2)} rows parsed, {len(set(s2))} unique, page states {stated[1]}")
    if len(s1) != stated[0]:
        print(f"  DISCREPANCY: section 1 table has {len(s1)} entries against a stated {stated[0]}")
    for name in (s1, s2):
        dups = [x for x, c in collections.Counter(name).items() if c > 1]
        if dups:
            print("  duplicates:", dups)
    print()
    for t in TARGETS:
        a = [x for x in s1 if t.lower() in x.lower()]
        b = [x for x in s2 if t.lower() in x.lower()]
        print(f"  {t:14} section1={a or '-'}  section2={b or '-'}")
    json.dump({"section1": s1, "section2": s2}, open("signatories.json", "w"),
              indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
