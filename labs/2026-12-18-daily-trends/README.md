# Day 6 — Local dates and daily trends

## Question and fixture

How do timestamp boundaries and days with no events change a daily report?
This AI-assisted lab uses eight synthetic events, integer cents, Python's
zoneinfo and an in-memory SQLite calendar LEFT JOIN. It assumes complete event
capture for the requested local dates; missing source coverage must not be
interpreted as zero activity in real data. Each input row is an independent event.

## Run from repository root

```bash
cd labs/2026-12-18-daily-trends
python3 solution.py > results.json
python3 verify.py
```

Python 3.12.16, SQLite 3.55.0, and an installed IANA timezone database
are required for the recorded execution. No third-party Python packages,
downloads or external services were used.

## Actual result

Both commands exited 0; seven tests passed. The range is December 13–17, 2026,
inclusive in America/Los_Angeles. Six events are included and two lie outside it.
These are synthetic event dates, not GitHub contribution counts.

| Local date | Events | Total cents | Cumulative cents | Change cents | Change % |
|---|---:|---:|---:|---:|---:|
| 2026-12-13 | 2 | 1500 | 1500 | null | null |
| 2026-12-14 | 1 | 2000 | 3500 | 500 | 33.33 |
| 2026-12-15 | 0 | 0 | 3500 | -2000 | -100 |
| 2026-12-16 | 2 | 1000 | 4500 | 1000 | null |
| 2026-12-17 | 1 | 500 | 5000 | -500 | -50 |

All values match the explicit expectations in verify.py; results.json is actual
program output. Tests cover the complete fixture and trends, empty input,
midnight/explicit offsets, summer and DST transitions, invalid inputs, leap day
and zero-value events, and normalization of basic ISO date ranges.

## Interpretation and limits

Convert timestamps into the reporting timezone before extracting dates: in winter,
07:59:59 UTC is still the previous LA date, while 08:00:00 UTC starts the next day.
The calendar preserves zero-event dates, so changes compare adjacent calendar
days rather than adjacent observed records. COUNT(e.day) avoids counting a
LEFT JOIN's empty placeholder as an event, while COALESCE supplies a zero total
under the complete-coverage assumption. The first day has no in-range baseline,
and a zero previous total makes percentage change undefined, so both use null.
DST rules come from the timezone database; deduplication, missing-source detection,
large-scale performance and business interpretations are outside this lab.
