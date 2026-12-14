# Day 2 — JOIN types and row multiplication

**Question:** How do INNER JOIN and LEFT JOIN change row counts, and when does a join inflate totals?

## Synthetic data

Three customers, three orders (two paid, one cancelled), and three tag assignments are defined in `fixture.sql`. Customer A has two paid orders; B has only a cancelled order; C has no orders. Order 10 has two tags. Amounts use integer cents. This AI-assisted exercise uses no real customer data.

## Run from the repository root

Python 3.9+ and the standard library are sufficient; no packages or downloads are required.

```sh
python3 labs/2026-12-14-sql-joins/solution.py
python3 labs/2026-12-14-sql-joins/verify.py
```

`solution.py` contains the five named SQL queries. It resolves the fixture relative to its file and creates a new in-memory database each time. Redirect its output to `results.json` to regenerate the saved results.

## Actual results

| Query | Result |
|---|---|
| INNER JOIN, paid orders | 2 rows: orders 10 and 11 |
| LEFT JOIN, paid condition in ON | 4 rows: A twice, B and C once with NULL order fields |
| Orders joined to tags | 3 rows: order 10 twice, order 11 once |
| Sum after joining directly to tags | 4,000 cents (inflated) |
| Sum after reducing tags to one row per order, then LEFT JOIN | 3,000 cents (correct) |

A LEFT JOIN preserves customers without matching paid orders when the paid filter is in ON; moving that filter to WHERE would remove the NULL matches. Two tag rows for one order multiply the order row and can inflate its amount when summed. Aggregating the tag table to one row per order before joining preserves the order-level total, including untagged orders. `SUM(DISTINCT amount_cents)` is not a general fix because different orders may have equal amounts. The example demonstrates join semantics, not real business performance.

## Verification

Six checks cover exact INNER/LEFT outputs, inflated versus correct totals, an untagged order, two distinct orders with equal amounts, and empty orders. Actual results are saved in `results.json`; execution evidence is linked in the daily log.
