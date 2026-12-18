#!/usr/bin/env python3
"""Starter learning template: summarise an IT audit readiness checklist CSV.

Sample / Demo only. Reads the CSV given on the command line (default:
it-audit-readiness-checklist.csv) and prints counts by area and status,
plus items not yet ready. It does not change anything.
"""
import csv
import sys
from collections import Counter


def main(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    print(f"Items: {len(rows)}")
    print("\nBy area:")
    for area, count in Counter(r["area"] for r in rows).most_common():
        print(f"  {area}: {count}")
    print("\nBy status:")
    for status, count in Counter(r["status"] for r in rows).most_common():
        print(f"  {status}: {count}")
    outstanding = [r for r in rows if r["status"].strip().lower() not in ("ready", "not-applicable")]
    print(f"\nOutstanding items: {len(outstanding)}")
    for r in outstanding:
        print(f"  [{r['status']}] {r['area']} - {r['evidence_item']}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "it-audit-readiness-checklist.csv")
