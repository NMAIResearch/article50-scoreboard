#!/usr/bin/env python3
"""Validate and reproduce the complete frozen Article 50 score snapshot.

Python standard library only. No network, keys or model execution. Validate
structure and frozen input identities before reporting per-product, per-item
and signatory summaries. A pass verifies these calculations and supplied bytes,
not source support for the scores, current law or every table in the paper.

Original implementation: Anthropic-assisted. Repair: OpenAI GPT-6-assisted.
Products from both providers are in the scored set; direct conflicts apply.
"""
import collections
import csv
import datetime
import hashlib
import io
import sys
from pathlib import Path
from urllib.parse import urlsplit

from parse_signatories import parse_verified, report as report_signatories

HERE = Path(__file__).resolve().parent
CSV_SHA256 = "faba02a2981950476880d76a0e78a8a9a6aa04bf209aded10b88ef3fffec2dfd"
FIELDS = ["product", "provider", "clause", "item_id", "answer", "evidence_url",
          "artefact_type", "accessed_date", "note"]
PROVIDERS = {"ChatGPT": "OpenAI", "Gemini": "Google", "Microsoft Copilot": "Microsoft",
             "Claude": "Anthropic", "Meta AI": "Meta", "Vibe": "Mistral AI",
             "FLUX": "Black Forest Labs", "Synthesia": "Synthesia", "Firefly": "Adobe",
             "Canva": "Canva", "Brand Studio": "Stability AI", "ElevenLabs": "ElevenLabs",
             "Cohere surface": "Cohere", "Aleph Alpha surface": "Aleph Alpha"}

PERMITTED = ("yes", "no", "no_artefact_found")
ARTEFACT_TYPES = ("model_card", "terms_of_service", "public_docs", "in_product", "filing")

ITEMS = ["1.1", "1.2", "1.3", "1.4", "2.1", "2.2", "2.3", "2.4", "5.1", "5.2"]
CLAUSE_OF = {"1.1": "50(1)", "1.2": "50(1)", "1.3": "50(1)", "1.4": "50(1)",
             "2.1": "50(2)", "2.2": "50(2)", "2.3": "50(2)", "2.4": "50(2)",
             "5.1": "50(5)", "5.2": "50(5)", "7.1": "50(7)"}

# The frozen snapshot scores ten artefact items per product. This denominator
# does not decide the legal scope of Article 50 for any individual product.
CONVERSATIONAL = {"ChatGPT", "Gemini", "Microsoft Copilot", "Claude", "Meta AI", "Vibe"}

# Screened out of the set on the consumer-reachable condition. Carried in the
# file because "signed the provider section, has no consumer surface" is a finding.
OUT_OF_SET = {"Cohere surface", "Aleph Alpha surface"}

SYM = {"yes": "Y", "no": ".", "no_artefact_found": "-"}


def load(path):
    """Read once so the digest describes the exact bytes parsed."""
    raw = Path(path).read_bytes()
    with io.StringIO(raw.decode("utf-8"), newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("CSV header does not match the frozen schema")
        rows = list(reader)
    return rows, hashlib.sha256(raw).hexdigest()


def validate(rows):
    """Check complete frozen product/item coverage without accepting scores as true."""
    if not rows:
        return ["empty score snapshot"]
    errors, seen = [], set()
    expected = {(p, item) for p in PROVIDERS
                for item in (["7.1"] if p in OUT_OF_SET else list(CLAUSE_OF))}
    for number, row in enumerate(rows, start=2):
        where = f"line {number}"
        if set(row) != set(FIELDS) or any(not isinstance(row.get(k), str) for k in FIELDS):
            errors.append(f"{where}: row does not match the CSV field schema")
            continue
        product, item = row["product"], row["item_id"]
        key = (product, item)
        if key in seen:
            errors.append(f"{where}: duplicate product/item key")
        seen.add(key)
        if product not in PROVIDERS:
            errors.append(f"{where}: unknown product")
        elif row["provider"] != PROVIDERS[product]:
            errors.append(f"{where}: provider does not match the frozen product")
        if item not in CLAUSE_OF:
            errors.append(f"{where}: unknown item")
        elif row["clause"] != CLAUSE_OF[item]:
            errors.append(f"{where}: item/clause mismatch")
        if row["answer"] not in PERMITTED:
            errors.append(f"{where}: answer is not permitted")
        if row["artefact_type"] and row["artefact_type"] not in ARTEFACT_TYPES:
            errors.append(f"{where}: artefact type is not recognised")
        url = row["evidence_url"]
        if row["answer"] in ("yes", "no") and not url:
            errors.append(f"{where}: answered cell has no evidence URL")
        if url:
            try:
                parsed = urlsplit(url)
                valid = parsed.scheme in ("https", "http") and bool(parsed.netloc)
            except ValueError:
                valid = False
            if not valid or any(ch.isspace() for ch in url):
                errors.append(f"{where}: evidence URL is not an HTTP(S) locator")
        date = row["accessed_date"]
        try:
            valid_date = datetime.date.fromisoformat(date).isoformat() == date
        except ValueError:
            valid_date = False
        if not valid_date:
            errors.append(f"{where}: access date is not a valid ISO date")
    if expected - seen:
        errors.append(f"missing {len(expected - seen)} required product/item keys")
    if seen - expected:
        errors.append(f"unexpected {len(seen - expected)} product/item keys")
    return errors


def denominator_items(product):
    return ITEMS


def main():
    if len(sys.argv) > 2:
        print("Usage: python3 reproduce.py [article50_scores.csv]", file=sys.stderr)
        return 2
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "article50_scores.csv"
    try:
        rows, digest = load(path)
        errors = validate(rows)
        if errors:
            raise ValueError("; ".join(errors))
        if digest != CSV_SHA256:
            raise ValueError("frozen score CSV identity mismatch")
        s1, s2, stated, output = parse_verified(HERE / "signatory_page_2026-08-05.html")
        if (HERE / "signatories.json").read_bytes() != output:
            raise ValueError("stored signatory lists differ from verified parsed output")
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        print(f"Snapshot verification refused: {type(error).__name__}: {error}", file=sys.stderr)
        return 1
    scored = {}
    for r in rows:
        scored.setdefault(r["product"], {})[r["item_id"]] = r["answer"]

    products = [p for p in scored if p not in OUT_OF_SET]
    products.sort(key=lambda p: (p not in CONVERSATIONAL, p))

    print(f"Article 50 public-evidence scorecard, re-run from {path}")
    print(f"{len(rows)} rows, {len(products)} products in set, "
          f"{len(OUT_OF_SET)} screened out and carried for the record.\n")

    print("Per product. Y yes, . no, - no artefact found.\n")
    head = "product".ljust(20) + "".join(i.rjust(4) for i in ITEMS) + "   7.1   evidenced"
    print(head)
    print("-" * len(head))
    for p in products:
        cells = "".join(SYM.get(scored[p].get(i), " ").rjust(4) for i in ITEMS)
        items = denominator_items(p)
        yes = sum(1 for i in items if scored[p].get(i) == "yes")
        missing = sum(1 for i in items if i not in scored[p])
        sig = SYM.get(scored[p].get("7.1"), " ")
        flag = f"   {missing} UNSCORED" if missing else ""
        print(f"{p:20}{cells}   {sig}   {yes}/{len(items)}{flag}")

    unscored = sum(1 for p in products for i in ITEMS if i not in scored[p])
    if unscored:
        print(f"\n  {unscored} cells are UNSCORED. A blank is not a result and is never counted as one.")

    print("\nPer item, across all products in the set.\n")
    for item in ITEMS:
        applies = [p for p in products if item in denominator_items(p)]
        counts = collections.Counter(scored[p].get(item, "unscored") for p in applies)
        n = len(applies)
        yes, no = counts.get("yes", 0), counts.get("no", 0)
        naf, un = counts.get("no_artefact_found", 0), counts.get("unscored", 0)
        line = (f"  {item} [{CLAUSE_OF[item]}]  yes {yes}/{n}   no {no}/{n}   "
                f"no artefact found {naf}/{n}")
        if un:
            line += f"   UNSCORED {un}/{n}"
        print(line)

    print("\nClause 50(7), reported separately and never added to the totals above.\n")
    sig = collections.Counter(scored[p].get("7.1", "unscored") for p in scored)
    total = len(scored)
    print(f"  7.1 [50(7)]  yes {sig.get('yes',0)}/{total}   no {sig.get('no',0)}/{total}"
          f"   (denominator includes the {len(OUT_OF_SET)} products screened out of the set)")

    print()
    report_signatories(s1, s2, stated)
    print(f"Frozen snapshot checks passed. {len(rows)} rows; complete unique coverage and input identities verified.")
    print("Source support, legal interpretation and whole-paper acceptance are not certified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
