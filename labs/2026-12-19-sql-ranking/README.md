# Day 7 — ROW_NUMBER versus RANK

AI-assisted, independent SQLite exercise using seven synthetic score records in two groups.

## Question

When scores tie, does "top two" mean exactly two rows or everyone whose competition rank is at most two?

## Run from repository root

```bash
python3 labs/2026-12-19-sql-ranking/solution.py > labs/2026-12-19-sql-ranking/results.json
python3 labs/2026-12-19-sql-ranking/verify.py
```

Recorded environment: Python 3.12.16, SQLite 3.55.0. Standard library only.
Input contract: non-null group names, unique integer item IDs and non-null integer scores.
Scores may be zero or negative. This is a ranking demonstration, not a general input validator.

## Actual results

Both commands exited 0. Five tests passed.

| Group | IDs in output order | ROW_NUMBER | RANK |
|---|---|---|---|
| A | 101, 102, 103, 104 | 1, 2, 3, 4 | 1, 1, 3, 4 |
| B | 201, 202, 203 | 1, 2, 3 | 1, 2, 2 |

Top two rows select IDs 101, 102, 201, 202.
Competition rank <= 2 also includes ID 203: five rows total.

## Interpretation

ROW_NUMBER uses score descending and unique ID ascending to select a deterministic number of rows.
RANK orders by score only, preserving equal ranks for tied scores and leaving gaps after ties.
Adding the unique ID to RANK's window ordering would break score ties and change the meaning.
RANK <= 2 means competition positions, not the top two distinct scores: group A's score 80 has rank 3.
The final query ORDER BY controls display order separately from each window's ranking order.

## Verification

Tests cover explicit expected ranks and gaps, top-two cutoff ties, reversed input order,
empty/singleton inputs, and all-equal negative scores.
This differs from day 4's deduplication: no row is deduplicated; the focus is ranking semantics.
Full output is in results.json.
