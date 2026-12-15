# Day 3 — NULL, COALESCE, and conditional aggregation

## Question and data

How do unknown amounts differ from real zero amounts in counts, totals, averages,
and paid-order summaries? This AI-assisted lab uses six **synthetic** orders in
`fixture.sql`, integer cents, and SQLite in memory. NULL means unknown; no source
project data or performance results are used. Python's standard library is enough.

## Run from the repository root

```bash
cd labs/2026-12-15-sql-null-coalesce
python3 solution.py > results.json
python3 verify.py
```

The fixture is located relative to the script, so no external files or services
are required. SQL is kept in the `QUERY` constant in `solution.py`.

## Actual results

Executed with Python 3.12.16 and SQLite 3.55.0; both commands exited 0.
`results.json` contains the output produced by the execution.

| Measure | Expected | Observed |
|---|---:|---:|
| All orders / known amounts / missing amounts | 6 / 4 / 2 | 6 / 4 / 2 |
| Sum of known amounts, cents | 2400 | 2400 |
| AVG(amount_cents), cents | 600 | 600 |
| AVG(COALESCE(amount_cents, 0)), cents | 400 | 400 |
| Paid orders / paid orders with unknown amount | 3 / 1 | 3 / 1 |
| Sum of known paid amounts, cents | 1200 | 1200 |
| Unknown status | 1 | 1 |
| Rows matched by IS NULL / = NULL | 2 / 0 | 2 / 0 |

## Interpretation

`COUNT(*)` counts every order, while `COUNT(amount_cents)`, `SUM`, and `AVG` use
known amounts; a real zero still participates in the average's denominator.
Replacing missing amounts with zero before averaging changes the denominator
from four to six and requires a business assumption, so the two averages are
reported separately. `COALESCE(SUM(...), 0)` is only a display fallback: a zero
display does not prove that the total is known, which is why missing counts and
the raw total remain visible. Conditional `CASE` expressions count paid orders
and their missing amounts separately; their known sum of 1200 cents is incomplete
because one paid amount is unknown. Use `IS NULL` to find missing values, since
`= NULL` evaluates to unknown and does not pass the WHERE filter.

## Verification

Six unittest cases passed: the complete fixture, NULL predicates, all-NULL
amounts, empty input, real zero alongside NULL, and pending/unknown statuses.
The empty-input case also confirms that `AVG(COALESCE(..., 0))` remains NULL when
there are no rows; it does not manufacture an observation. These checks validate
small synthetic examples, not production data quality.
