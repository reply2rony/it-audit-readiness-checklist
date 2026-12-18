# IT Audit Readiness Checklist

A starter, sample-only checklist for preparing IT evidence before an
internal or external audit: what to gather, who owns it, where it lives,
and whether it is current.

![Sample / Demo diagram](docs/diagram.png)

## What this is

- A plain-language starting point for IT audit preparation.
- A sample CSV checklist you can adapt: audit area, evidence item,
  sample owner, review cycle, status, and notes.
- A small starter learning script that summarises the checklist by
  area and status, and lists items not yet ready.

## What this is not

- Not audit advice and not a guarantee of passing any audit.
  Requirements depend on your auditor, standards, contracts, and laws —
  confirm the evidence list with your auditor before relying on it.
- Not a record of any real company. All rows are invented examples.
- Not a claim of production use. This is a learning template.

## How to use

1. Copy `it-audit-readiness-checklist.csv` and replace the sample rows
   with the evidence your auditor actually asked for.
2. For each item, name an owner, set a review cycle, and record where
   the current evidence is stored (never in a public repository).
3. Update `status` as evidence is gathered: `not-started`,
   `in-progress`, `ready`, or `not-applicable`.
4. Run the starter script to see what is still outstanding:

```bash
python3 scripts/audit-summary.py it-audit-readiness-checklist.csv
```

## Files

| File | Purpose |
| --- | --- |
| `it-audit-readiness-checklist.csv` | Sample readiness checklist |
| `docs/audit-guide.md` | How to prepare and review evidence |
| `docs/diagram.png` | Sample / Demo readiness-flow diagram |
| `scripts/audit-summary.py` | Starter learning script (summary only) |
| `SECURITY.md` | Handling notes for this template |

## Licence

MIT — see `LICENSE`. Sample / Demo content only.
