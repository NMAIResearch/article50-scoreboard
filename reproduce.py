#!/usr/bin/env python3
"""Re-run the Article 50 public-evidence scorecard from article50_scores.csv.

Python 3 standard library only. No dependencies, no API keys, no network.

    python3 reproduce.py [path/to/article50_scores.csv]

Prints a per-product and per-clause summary with numerator and denominator on
every count, then validates the file. Exits non-zero if any row carries an
answer outside the three permitted values, or has an empty evidence_url where
the answer is yes or no.

AI disclosure: parts of this script were artificially generated with AI assistance,
from a model made by Anthropic, and reviewed by the author. Errors in code do not announce themselves
the way errors in prose do: a wrong constant or a mis-set filter still returns a
clean number. That is the reason the data ships with the script. Re-run it and
check the arithmetic rather than taking either party's word for it.
"""
import collections
import csv
import sys

PERMITTED = ("yes", "no", "no_artefact_found")
ARTEFACT_TYPES = ("model_card", "terms_of_service", "public_docs", "in_product", "filing")

ITEMS = ["1.1", "1.2", "1.3", "1.4", "2.1", "2.2", "2.3", "2.4", "5.1", "5.2"]
CLAUSE_OF = {"1.1": "50(1)", "1.2": "50(1)", "1.3": "50(1)", "1.4": "50(1)",
             "2.1": "50(2)", "2.2": "50(2)", "2.3": "50(2)", "2.4": "50(2)",
             "5.1": "50(5)", "5.2": "50(5)", "7.1": "50(7)"}

# Every product in the set carries a denominator of 10.
# An earlier rule gave generation tools a denominator of 5, on the assumption that
# a prompt-to-image tool does not "interact". Guidelines paragraph (30)(ii) says the
# opposite: "the interaction may be a one-time exchange (e.g. single prompt followed
# with a single reply)". A denominator that excluded generation tools from the 50(1)
# items was withdrawn against that paragraph before publication; the note records it.
# Scoring generation tools on the 50(1) items is not a finding that they are in scope
# of Article 50(1). It is a refusal to decide that question by omitting them.
CONVERSATIONAL = {"ChatGPT", "Gemini", "Microsoft Copilot", "Claude", "Meta AI", "Vibe"}

# Screened out of the set on the consumer-reachable condition. Carried in the
# file because "signed the provider section, has no consumer surface" is a finding.
OUT_OF_SET = {"Cohere surface", "Aleph Alpha surface"}

SYM = {"yes": "Y", "no": ".", "no_artefact_found": "-"}


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def validate(rows):
    """Return a list of error strings. Empty list means the file passed."""
    errors = []
    for i, r in enumerate(rows, start=2):  # header is line 1
        where = f"line {i} ({r.get('product','?')} {r.get('item_id','?')})"
        if r["answer"] not in PERMITTED:
            errors.append(f"{where}: answer {r['answer']!r} not in {PERMITTED}")
        if r["answer"] in ("yes", "no") and not r["evidence_url"].strip():
            errors.append(f"{where}: answer is {r['answer']!r} with an empty evidence_url")
        if r["artefact_type"] and r["artefact_type"] not in ARTEFACT_TYPES:
            errors.append(f"{where}: artefact_type {r['artefact_type']!r} not recognised")
        if r["item_id"] in CLAUSE_OF and r["clause"] != CLAUSE_OF[r["item_id"]]:
            errors.append(f"{where}: item {r['item_id']} recorded under clause {r['clause']}")
        if not r["accessed_date"].strip():
            errors.append(f"{where}: no access date")
    return errors


def denominator_items(product):
    return ITEMS


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "article50_scores.csv"
    rows = load(path)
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

    errors = validate(rows)
    print()
    if errors:
        print(f"VALIDATION FAILED, {len(errors)} problem(s):")
        for e in errors:
            print("  " + e)
        return 1
    print(f"Validation passed. {len(rows)} rows, all answers permitted, "
          "every yes and no carries an evidence URL and an access date.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
