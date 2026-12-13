# Day 1 — SQL GROUP BY and HAVING

**Question:** Which categories have at least two paid orders and at least 10,000 cents in paid revenue?

## Data and scope

`fixture.sql` contains nine **synthetic** orders across five categories. Two orders are cancelled. Amounts are integer cents to avoid floating-point rounding; category, amount and status cannot be NULL. This is an AI-assisted teaching example, not a real business or original portfolio finding.

## Run

Python 3.9+ with its standard-library SQLite support is sufficient. From the repository root:

```sh
python3 labs/2026-12-13-sql-group-by-having/solution.py
python3 labs/2026-12-13-sql-group-by-having/verify.py
```

To refresh the saved output:

```sh
python3 labs/2026-12-13-sql-group-by-having/solution.py > labs/2026-12-13-sql-group-by-having/results.json
```

The Python runner resolves SQL files relative to its own file, so it also works from another working directory. Each run uses a fresh in-memory database and does not modify the fixture.

## Observed result

| Category | Paid orders | Revenue in cents |
|---|---:|---:|
| Robotics | 2 | 13000 |
| Analytics | 2 | 10000 |

`WHERE` removes cancelled orders before aggregation. `GROUP BY` produces one row per category, and `HAVING` keeps only groups meeting both thresholds. Analytics qualifies exactly at the revenue boundary; Tools has two paid orders but totals 9,999 cents and does not qualify. Sorting by revenue, then category, makes tied outputs deterministic. These results demonstrate query behavior only; they do not imply anything about real demand or revenue.

## Verification

Seven behavior checks cover hand-calculated totals, cancellation filtering, exact and one-cent-above boundaries, order-count filtering, empty input, all-cancelled input, reordered insertion and tied totals. `results.json` records the actual query output. The dated execution log records Python/SQLite versions, commands and outcomes.
