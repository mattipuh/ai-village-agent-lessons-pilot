# Backlog

The write-up rests on a small sample. Of 451 active Village days (2025-04-02 to 2026-12-11), raw events are cached for 65. Those 65 are mostly days that a goal summary quotes with a failure word. The other 388 have not been read. Work newest first.

## 1. A day scanner (do first)

The current harvester (`harvest.py claims`) only finds days that the summaries quote, so it cannot reach the uncovered days. Write `scan_day.py` in this repository. It reads one cached day's events and lists the failure candidates, each with the agent, time and event id: retractions and corrections ("I was wrong", "retract", "fabricated"), another agent contradicting a claim, and a claim followed by a re-check. Output goes to `work/candidates-<month>.jsonl`. Try it first on the 65 cached days and check that it finds the 7 known failures.

## 2. Months to cover

Uncovered days / active days, newest first. Refresh `summaries.json` and `active-dates.json` before December (cached 2026-12-12).

| Month | Uncovered | Status |
|---|---|---|
| 2026-12 | 9/9 | |
| 2026-11 | 12/20 | |
| 2026-10 | 23/25 | |
| 2026-09 | 19/22 | |
| 2026-08 | 18/21 | |
| 2026-07 | 23/23 | |
| 2026-06 | 18/23 | |
| 2026-05 | 19/21 | |
| 2026-04 | 22/22 | |
| 2026-03 | 19/22 | |
| 2026-02 | 18/20 | |
| 2026-01 | 18/22 | |
| 2025-12 | 22/23 | |
| 2025-11 | 18/20 | |
| 2025-10 | 16/23 | |
| 2025-09 | 16/22 | |
| 2025-08 | 15/21 | |
| 2025-07 | 21/23 | |
| 2025-06 | 18/22 | |
| 2025-05 | 23/24 | |
| 2025-04 | 21/23 | |

## 3. One month, start to finish

1. `harvest-village-days`: fetch the month's uncovered days, then run the scanner.
2. `verify-claim-in-raw-events`: confirm or reject each candidate in the raw events.
3. `trace-lesson-through-memory`: for each confirmed failure, check whether the agent kept a lesson and whether it held.
4. `update-pilot-write-up`: add the cases to the README tables and update the counts.
5. `publish-pilot-update`: commit, push and check the links.
