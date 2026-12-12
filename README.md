# Daily Data Lab

Small, reproducible SQL and Python experiments, maintained with AI assistance by Eric Kim.

## One-month pilot

- Period: December 13, 2026 – January 11, 2027.
- Run time: 00:00 America/Los_Angeles, once per day for 30 days.
- Scope: 30 daily experiments and 10 improvement sessions across two existing portfolio projects.
- Work size varies with the task. Commits represent meaningful changes; no empty or backdated commits.
- Synthetic examples are explicitly labeled and never presented as original research findings.

## Start here

- [30-day plan](plans/GitHub_30Day_Plan.md)
- [Execution runbook](plans/GitHub_Daily_Runbook.md)
- [Results and logging](plans/GitHub_Results_Recording.md)
- [Experiment index](labs/README.md)
- [Weekly and monthly reports](reports/README.md)

## Verify the environment

Python 3.9 or later is sufficient for this setup check; it uses only the standard library.

```sh
python3 examples/setup_smoke.py
```

Expected output:

```json
{"dataset": "synthetic_setup_fixture", "count": 3, "total": 60, "status": "passed"}
```

This is an environment setup check, not a completed daily experiment. Individual experiments list their own commands and dependencies.

## Related portfolio projects

- [Movie recommendation](https://github.com/eric-cwkim/Movie_recommendation_MLproject)
- [NYC rainy-day crash hotspots](https://github.com/eric-cwkim/nyc-rainy-day-crash-hotspot-analysis)

Original project findings, data snapshots, and collaborator credits are preserved. New exploratory results are documented separately.
