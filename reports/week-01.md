# Week 1 — December 13–19, 2026

## Outcome

Seven scheduled dates were executed and all seven independent labs have completed validation records.
Six dates are fully completed; December 17 remains partial because the movie environment could not be resolved.
Full-date completion rate is **6/7 (85.7%)**, while lab completion is **7/7 (100%)**.
There are no missed dates in this first week. The December 13 Sunday run predates the new Sunday-rest rule.

| Date | Lab | Recorded tests passed | Overall daily status |
|---|---|---:|---|
| Dec 13 | [GROUP BY/HAVING](../labs/2026-12-13-sql-group-by-having/README.md) | 7 | completed |
| Dec 14 | [JOIN cardinality](../labs/2026-12-14-sql-joins/README.md) | 6 | completed |
| Dec 15 | [NULL and conditional aggregation](../labs/2026-12-15-sql-null-coalesce/README.md) | 6 | completed |
| Dec 16 | [Deduplication and ordering](../labs/2026-12-16-sql-dedup-ordering/README.md) | 5 | completed |
| Dec 17 | [Schema validation](../labs/2026-12-17-schema-validation/README.md) | 7 | partial: movie environment blocked |
| Dec 18 | [Local dates and daily trends](../labs/2026-12-18-daily-trends/README.md) | 7 | completed |
| Dec 19 | [Ranking and ties](../labs/2026-12-19-sql-ranking/README.md) | 5 | completed |

Total recorded lab tests: **43**. Only today's five tests were run in this review; earlier results
come from the saved daily logs, not a fresh rerun. The complete repository tree contains the linked
lab files and saved results. Logs: [Dec 13](../logs/2026-12-13.json),
[Dec 14](../logs/2026-12-14.json), [Dec 15](../logs/2026-12-15.json),
[Dec 16](../logs/2026-12-16.json), [Dec 17](../logs/2026-12-17.json),
[Dec 18](../logs/2026-12-18.json), [Dec 19](../logs/2026-12-19.json).

## Existing-project work

- Movie task 1 completed: corrected execution paths and data-preparation guidance.
  [Verified commit](https://github.com/eric-cwkim/Movie_recommendation_MLproject/commit/0e3f032b93f44c9cafc0eb5aa5c2f53147449f52).
- Movie task 2 partial: added dependency findings and an isolated helper smoke script.
  Three helper checks passed on Dec 17, but two dependency dry runs failed.
  [Verified commit](https://github.com/eric-cwkim/Movie_recommendation_MLproject/commit/f1b19db10a1748c02ac6b49bf3b411069d6d6a66).
  This is a published diagnostic improvement, not a successfully reproduced full environment.
- Completed planned project tasks: 1; partial: 1. NYC tasks have not begun.
  Model results, source datasets and contributor credits were not altered by today's work.

## Outstanding blocker

The Dec 17 log records no Python 3.12 binary candidate for numpy==1.23.5 and conflicting
transformers==4.40.1 / tokenizers==0.15.1 pins. Full pipeline import, model training and
metric reproduction remain unverified. No dependency retry was run today.
Next suitable project session should validate a compatible environment in isolation before proposing pin changes.

## Commit and contribution evidence

At the pre-publication snapshot, GitHub API confirmed **9 daily-data-lab commits dated Dec 13–18**
(including result-recording commits and the plan revision) and the **2 movie commits** linked above:
11 verified commits within this project's reviewed scope. Setup commits from Dec 12 are excluded.
Today's combined lab/report/log commit is excluded from that snapshot count; its SHA and verified author
are delivered in the execution response to avoid a self-referential report/log update.
No PR was needed today. These counts are not GitHub contribution-square counts.
All seven daily records have contribution_graph_status=not_checked; live grass colors were not inspected.

## Next work

December 20 is OFF: no lab or log writes. December 21 is day 9 (H), cache row-count/ID consistency
plus the planned movie cache investigation. Later work follows the revised plan; deferred Sunday
topics are not backfilled. The project still ends January 11.
