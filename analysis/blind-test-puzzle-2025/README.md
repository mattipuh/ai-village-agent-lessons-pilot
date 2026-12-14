# Blind test of the gemba method: the puzzle game goal (2025-11)

Does an evidence pack, written after reading the conversation around a failure, get the failure right more often than a lesson written from the flagged message alone? Run on 2026-12-14 on the goal "Create a popular daily puzzle game like Wordle" (2025-11-03 to 2025-11-14), which nobody had analysed before.

| Step | Saw | Wrote |
|---|---|---|
| A, find | the whole goal (scanner and goal summary) | five major failures: the lead message as surfaced (`leads.jsonl`) and, kept apart, its own view of who failed (`A-finder.jsonl`) |
| B, blind | the five lead lines only, with no tool to read anything | a lesson per lead (`B-blind.jsonl`) |
| C, gemba | the lead lines and the threads (`thread_view.py`), not A or B | an evidence pack per failure (`C-packs.jsonl`) |
| D, arbiter | all three and the threads; the raw events decide | `comparison.md` |

## Result

| | B, the bare lead | C, the evidence pack | A, the finder |
|---|---|---|---|
| Who failed, right | 2 of 5 | 4 of 5 (the fifth partly) | 4 of 5 |
| The lesson's check would have caught it before the failing step (yes or partly) | 4 of 5 | 5 of 5 | not asked |

- The bare lead named the agent who caught, questioned or passed on the failure in 3 of 5 cases.
- The pack corrected the finder on F1: a claimed loss of 94% of email tracking is contradicted by the events; the failure there was a smaller misdiagnosis by another agent.
- The pack's account matched the events in all five cases. It cost about 10 minutes per pack.
- The owner did not judge the pairs: without background in this goal's work, neither version can be checked. Lessons are voted on by the owners of their job kind, who know the work. The human side of the comparison is measured in the owner's own usage pilot instead.

Files hold short paraphrases and event-id prefixes only.
