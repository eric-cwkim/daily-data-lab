# Day 4 — Deduplication and deterministic ordering

## Question and synthetic data

How can repeated event records be reduced to one reproducible survivor per
business event? This AI-assisted lab uses eight synthetic records in fixture.json.
Each row is [source_id, event_id, updated_at, score]. Source IDs are stable and
unique, event IDs and scores are non-null, and timestamps use the same fixed-width
UTC format. Python's standard library is the only dependency.

## Selection policy

Keep the latest updated_at per event_id. For equal timestamps, keep the greatest
source_id as an explicit conflict-resolution policy. This ID breaks ties; it
does not establish which conflicting score is factually correct. Sort survivors
by score descending, then event_id ascending using binary collation.

## Run from the repository root

```bash
cd labs/2026-12-16-sql-dedup-ordering
python3 solution.py > results.json
python3 verify.py
```

## Actual results

Executed with Python 3.12.16 and SQLite 3.55.0; both commands exited 0.

| Measure | Expected | Observed |
|---|---|---|
| Raw records | 8 | 8 |
| DISTINCT event_id, updated_at, score | 7 | 7 |
| One survivor per event_id | 4 | 4 |
| Ordered source IDs | 202, 301, 402, 103 | 202, 301, 402, 103 |
| Ordered event IDs | B, C, D, A | B, C, D, A |
| Ordered scores | 90, 90, 90, 80 | 90, 90, 90, 80 |

Full execution output is in results.json. Five tests passed, including 30 seeded
input shuffles, a newer version with a lower score, deduplication idempotence,
empty input, and the expected survivors/counts for the fixture.

## Interpretation and limits

DISTINCT removes identical projected payloads but leaves multiple versions of a
business event, so it reduces eight rows to seven rather than four.
The NOT EXISTS query removes any record for which a preferred version exists,
preserving the whole selected row instead of mixing unrelated column maxima.
An explicit source-ID tie-breaker makes survivor selection independent of
insertion order, and the final event-ID tie-breaker orders equal scores.
Timestamp comparison here assumes canonical fixed-width UTC text; mixed time
zones, missing keys, and invalid timestamps need validation before this query.
The tiny fixture establishes correctness under this policy, not large-table
performance or the factual accuracy of conflicting source records.
