#!/usr/bin/env python3
"""Verify the frozen Commission signatory capture and reconstruct its stored lists.

Default operation reports without writing. --output PATH creates a new file and
refuses existing destinations. This parser accepts the frozen capture format,
not arbitrary future pages. No network access or model execution is performed.

Original parser: Anthropic-assisted. Repair: OpenAI GPT-6-assisted. Products from
both providers are in the scored set. A passed check does not establish legal
status, score support or acceptance of the paper.
"""
import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE_SHA256 = "520465fc18aed9d2c05843662305722aeb73497ff89136fea7b5328ec528b13a"
OUTPUT_SHA256 = "d16b6f86c4f614870fe28a9f6ab9a844a855b255b59d75b3e8081dcc702ed826"
TARGETS = ["OpenAI", "Anthropic", "Google", "Microsoft", "Meta", "Mistral", "Cohere",
           "Aleph Alpha", "Adobe", "Canva", "Black Forest", "Synthesia", "Stability", "ElevenLabs"]


def parse_source(raw):
    """Validate table structure before extracting or interpreting its contents."""
    src = raw.decode("utf-8")
    opening = '<tbody class="ecl-table__body">'
    if src.count(opening) != 1:
        raise ValueError("expected exactly one signatory table body")
    start = src.index(opening) + len(opening)
    end = src.find("</tbody>", start)
    if end == -1:
        raise ValueError("signatory table body is not closed")
    body = src[start:end]
    rows = re.findall(r'(?s)<tr class="ecl-table__row">(.*?)</tr>', body)
    if not rows or len(re.findall(r"<tr\b", body)) != len(rows):
        raise ValueError("missing or malformed signatory rows")
    s1, s2 = [], []
    for row in rows:
        cells = re.findall(r"(?s)<td\b[^>]*>(.*?)</td>", row)
        if len(cells) != 2 or len(re.findall(r"<td\b", row)) != 2:
            raise ValueError("each signatory row must contain exactly two cells")
        values = [html.unescape(re.sub(r"<[^>]+>", "", cell)).strip() for cell in cells]
        if not any(values):
            raise ValueError("empty signatory row")
        if values[0]:
            s1.append(values[0])
        if values[1]:
            s2.append(values[1])
    if not s1 or not s2:
        raise ValueError("each signatory section must contain entries")
    if len(set(s1)) != len(s1) or len(set(s2)) != len(s2):
        raise ValueError("duplicate entry within a signatory section")
    totals = re.findall(
        r"Section 1 signatories</strong>:\s*(\d+).*?Section 2 signatories</strong>:\s*(\d+)",
        src, re.S)
    if len(totals) != 1 or any(int(n) <= 0 for n in totals[0]):
        raise ValueError("missing, duplicate or invalid stated signatory totals")
    return s1, s2, tuple(map(int, totals[0]))


def parse_verified(path):
    """Bind the parsed result to the original capture and deposited output bytes."""
    raw = Path(path).read_bytes()
    s1, s2, stated = parse_source(raw)
    if hashlib.sha256(raw).hexdigest() != PAGE_SHA256:
        raise ValueError("frozen signatory capture identity mismatch")
    output = json.dumps({"section1": s1, "section2": s2}, indent=1, ensure_ascii=False).encode("utf-8")
    if hashlib.sha256(output).hexdigest() != OUTPUT_SHA256:
        raise ValueError("parsed lists differ from the frozen output identity")
    return s1, s2, stated, output


def report(s1, s2, stated):
    for section, entries, count in [(1, s1, stated[0]), (2, s2, stated[1])]:
        print(f"section {section}: {len(entries)} rows parsed, {len(set(entries))} unique, page states {count}")
        if len(entries) != count:
            print(f"  DISCREPANCY: section {section} table has {len(entries)} entries against a stated {count}")
    for target in TARGETS:
        first = [x for x in s1 if target.lower() in x.lower()]
        second = [x for x in s2 if target.lower() in x.lower()]
        print(f"  {target:14} section1={first or '-'}  section2={second or '-'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", nargs="?", type=Path, default=HERE / "signatory_page_2026-08-05.html")
    parser.add_argument("--output", type=Path, help="create a new file; existing paths are refused")
    args = parser.parse_args()
    try:
        s1, s2, stated, output = parse_verified(args.capture)
        if args.output is not None:
            with args.output.open("xb") as stream:
                stream.write(output)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Signatory verification refused: {type(error).__name__}: {error}", file=sys.stderr)
        return 1
    report(s1, s2, stated)
    print("Frozen capture and parsed-output identities verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
