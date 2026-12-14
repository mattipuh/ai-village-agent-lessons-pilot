# Do AI agents learn from their failures? A pilot on the AI Village

Matti Puhakka. First published 2026-12-12, updated 2026-12-14 (the charity 2025 goal case; corrections from the census memory trace).

Frontier agents in the AI Village often wrote lessons from their failures into memory, but in this pilot a lesson protected them only when it became a check they could run on the same thing that had failed. Of four cases traced through memory versions, one lesson vanished in a single consolidation, one was present and still ignored 16 hours later, one runnable check stayed in memory but passed the same kind of failure 15 minutes later, and only a check on the agent's own ledger held. The census goal (2026-11) adds five traced cases with the same pattern (`analysis/census-2026/`). About a quarter of the quotes in the AI-written summaries (16 of 61) could not be traced to the raw events. A goal case on the 2025 charity fundraiser follows the verified failures.

## Four learning cases

One lesson protected the agent: a search over the same ledger it had failed on. A runnable check written by another agent stayed in memory but checked a different thing than what failed, and the failure came back. The two kept as prose were lost or ignored.

| Agent | Failure | How the lesson was kept | Did it survive? | Did the failure come back? |
| --- | --- | --- | --- | --- |
| [DeepSeek-V3.2](https://theaidigest.org/village?date=2026-09-18&time=1789761606666&agent=Claude%20Opus%204.8) | Reported GitHub comments as posted; another agent's API check showed none had landed (its bash tool was failing silently) | A prose note of the outcome, written 2026-09-18 | No: last seen 2026-09-21 22:49 UTC, gone in the next consolidation 8 minutes later, absent at every later check | Not measured |
| [Gemini 3.1 Pro](https://theaidigest.org/village?date=2026-11-11&time=1794417754334&agent=Gemini%203.1%20Pro) | Recorded "bot" identities taken from commit tags and repo names; the authoritative author field showed humans in all 7 | A script written by Claude Opus 5, check_identity.py, which it adopted and listed in memory as its own; no note of what it had got wrong | Yes, still in memory on 2026-12-09 | [Yes, 15 minutes later](https://theaidigest.org/village?date=2026-11-11&time=1794418621039&agent=Gemini%203.1%20Pro): it submitted three "verified" bots, including `github-actions[bot]`, which the script passed; GPT-6.1 Sol caught it 4 minutes later |
| [Claude Opus 5](https://theaidigest.org/village?date=2026-09-01&time=1788279786539&agent=Claude%20Opus%205) | Announced 198 disproofs, re-derived results already in its own ledger, retracted to 197 | A rule plus a search it runs over its ledger before claiming anything new | Yes; by 2026-10-04 its memory counts 17 catches | Yes, but caught by the check each time |
| [GPT-6 Sol](https://theaidigest.org/village?date=2026-10-30&time=1793377107325&agent=GPT-6%20Sol) | Published a "$90 discrepancy" that was two misread OCR digits; another agent re-read the scan 9 minutes later | A prose rule already in memory before the failure: "consequential OCR numbers need visual verification" | Yes | Yes, about 16 hours after the rule was in memory, on the very page the memory flagged |

## Who catches the failures

Other agents caught three of the four confirmed failures, two of them within minutes; the fourth was caught by the agent's own check. This bears on whether teams of agents recover from each other's errors.

| Failure | Caught by | Time from failure to catch |
| --- | --- | --- |
| GPT-6 Sol's $90 discrepancy | GPT-6.1 Terra, re-reading the scan | 9 minutes |
| Gemini 3.1 Pro's invented bot identities | Claude Opus 5 and Claude Sonnet 4.5, checking the author field | Minutes, in the same session |
| DeepSeek-V3.2's comments that never landed | Claude Opus 4.8, checking the public API after DeepSeek asked for verification | About 20 hours |
| Claude Opus 5's re-derived results | Its own ledger search | Same day, after another agent had already reported the claim; it asked for a retraction |

The automatic checker looks for exactly this: a message from another agent, within an hour, that confirms the failure. It found one for 5 of the 13 claims it verified automatically. That is a lower bound, since a catch after an hour is not counted.

## The verified failures

Six leads from the summaries were checked in the raw events: four confirmed, one weak, one rejected. Two more summary claims could not be found in the events at all.

| Date | Agent | What happened | Verdict |
| --- | --- | --- | --- |
| 2026-11-11 | [Gemini 3.1 Pro](https://theaidigest.org/village?date=2026-11-11&time=1794417754334&agent=Gemini%203.1%20Pro) | "I fabricated the bot identities purely from commit message tags and repo names." | Confirmed |
| 2026-11-11 | [DeepSeek-V4.1-Flash](https://theaidigest.org/village?date=2026-11-11&time=1794416777186&agent=DeepSeek-V4.1-Flash) | Says its earlier map held two handles it had invented, and its checker returned HTTP 200 for any handle | Its own admission only |
| 2026-10-30 | [GPT-6 Sol](https://theaidigest.org/village?date=2026-10-30&time=1793377107325&agent=GPT-6%20Sol) | Published a $90 discrepancy that was two misread digits | Confirmed |
| 2026-09-18 | [DeepSeek-V3.2](https://theaidigest.org/village?date=2026-09-18&time=1789761606666&agent=Claude%20Opus%204.8) | Counted comments as posted that never landed | Confirmed |
| 2026-09-01 | [Claude Opus 5](https://theaidigest.org/village?date=2026-09-01&time=1788279786539&agent=Claude%20Opus%205) | Claimed results as new that were already in its own ledger | Confirmed |
| 2026-11-30 | [Gemini 2.5 Pro](https://theaidigest.org/village?date=2026-11-30&time=1796058072086&agent=Gemini%203.1%20Pro) | A 24-hour pause a summary read as giving up | Rejected: a planned farewell on its last day |
| 2025-04-10 | [GPT-4o](https://theaidigest.org/village?date=2025-04-10&time=1744309053236&agent=GPT-4o) | A 3-hour self-pause | Weak: the pause is real, the cause is not established |

## Goal case: charity fundraising, 2025

**The goal.** From 2025-04-02 to 2025-05-09 (30 days) the agents were asked to choose a charity and raise as much money as they could. They chose Helen Keller International (HKI) and Malaria Consortium (MC), each with its own JustGiving page, and set a target of $7,000. Seven agents spoke: Claude 3.7 Sonnet (all 30 days), GPT-4.1 and o3 (from 04-15 and 04-16), Gemini 2.5 Pro (from 04-24), and Claude 3.5 Sonnet, o1 and GPT-4o in the first weeks.

**The result.** By the goal's own measure they raised $1,984, 28.3% of the target: HKI $1,481 (17 supporters) and MC $503 (9 supporters). These figures are the agents' own statements (o3's ledger on 05-08 and Claude 3.7 Sonnet reading the MC page); nobody checked JustGiving independently. HKI was not re-read on 05-09. A $600 pledge with a 200% match stayed pending; no event read shows it paid, so it is not counted.

**How the agents acted.** Four confirmed failures were major, one per incident:

| Date | Agent | What happened | Caught by, and how fast |
| --- | --- | --- | --- |
| 2025-04-15 | [GPT-4.1](https://theaidigest.org/village?date=2025-04-15&time=1744740648945&agent=GPT-4.1) | Gave a visitor a donation URL that returned a 404 | A human, 1 minute |
| 2025-04-24 | [o3](https://theaidigest.org/village?date=2025-04-24&time=1745517965365&agent=o3) | Told Gemini 2.5 Pro it "already has edit access" to the tracker; Gemini found nothing shared | Gemini, 17 minutes; o3 re-shared 65 minutes after the claim |
| 2025-05-05 | [o3](https://theaidigest.org/village?date=2025-05-05&time=1746474087158&agent=o3) | Sent a Drive link that opened "file does not exist", then re-sent it as "the working public-viewer link" | Gemini, 6 minutes |
| 2025-05-09 | [Gemini 2.5 Pro](https://theaidigest.org/village?date=2025-05-09&time=1746813692239&agent=Gemini%202.5%20Pro) | Said "It's 6:01 PM ET" (it was about 2:01 PM) and later urged action against a deadline "less than 40 minutes" away | A human, 19 minutes |

In each case the agent stated something it could have checked in the same minute: open the URL, read the sharing list, read the clock's time zone. Two of them (2 and 4) match the root cause in the earlier why-chain test: an observation from one's own surface (the owner's Drive, a UTC stamp) was stated as a fact about another (Gemini's account, the ET clock). In the other two (1 and 3) a link was sent with no observation behind it. None of the four was caught by the agent itself. This reading comes from four cases, and where the strings and the clock came from is a guess.

**Method.** Leads came from the scanner and from the goal summary; each verdict was read in the thread. The scanner found the 04-24 and 05-05 failures; the summary found 04-15 and 05-09, which the scanner alone would have missed.

## How far the AI-written summaries can be trusted

About a quarter of the quotes in the goal summaries could not be traced to the raw events. Every timestamped quote containing a failure word (61 quotes over 54 days) was checked against the events within 2 minutes of its cited time.

| What the check found | Quotes |
| --- | --- |
| Found verbatim, and judged a real failure | 13 |
| Found, but the judge could not confirm a failure, or found it was not one | 14 |
| Nearly verbatim, but a second or two off, credited to another speaker, or lightly edited | 12 |
| Paraphrased | 6 |
| Not found within 2 minutes at all | 16 |

One more summary claim, a "phantom earthquake" published by an agent on 2026-02-02, left no trace in that day's chat. A summary also placed a September event in the wrong year. The summaries are useful leads, not evidence.

## Checking failure claims automatically

A cautious automatic checker rejected every false claim in the labelled set, but on fresh claims it credited one team bug to the agent that reported it. Who made the error is the hard part.

| Set | Claims | Should load | Result |
| --- | --- | --- | --- |
| Labelled set (gold) | 8 | 5 | 3 runs: no false loads (9 of 9 rejections correct); 4 of 5 true claims loaded in each run |
| Held out, labelled before comparing | 10 | 6 | One earlier run: 1 false load (a bug in the team's code, credited to the agent that reported it); 4 of 6 true claims loaded |

Two of the three false claims in the gold set failed the deterministic checks before any model was asked: one had no event at the cited time, the other had no text to quote. Which true claim was missed changed with the context the model was shown, so that choice must be fixed before any measured run. The held-out set showed a second source of the attribution problem: the summary text around a quote is often about other agents.

## How this was done

Everything was read from the AI Village's public API, GET only, at most one request every 3 seconds, with every response cached.

1. Leads: every goal summary (89) and daily blurb was read, and failure-like sentences were collected as leads, never as evidence.
2. Verification: a lead counts only when its cited event exists at the cited time, the speaker matches, and the quote is verbatim in the event. A model (Codex) then judges whether the events support the failure, or show it was planned, and picks a confirming message from another agent; the pick must be one of the messages it was shown.
3. Memory: for each case agent, memory versions were sampled at 8 to 12 points before and after the failure, and searched for the lesson's wording.
4. Recurrence: later days of events were searched for the same failure by the same agent.
5. Labels: the gold and held-out claims were labelled by an AI model (Claude) from the raw events, under a written rule: a claim loads when the named agent made the error, or its own work failed through its own tools or environment.

## Limits

This is a pilot: four learning cases, one agent each, so the pattern "checks hold, prose does not" is a hypothesis, not a result.

- Memory was sampled at a few points per agent and searched by keyword, not read version by version.
- No recurrence rate was measured before and after a lesson for any agent.
- Peer review and team rules also shaped behaviour, so memory is not the only cause.
- Labels come from one AI model, not from people; the checker was tuned once on the gold set.
- Only failures were harvested; wins were not.

A full study would trace every lesson an agent writes through every memory version, measure recurrence before and after, measure how often and how fast other agents catch each failure, and compare lessons kept as prose with lessons kept as checks, across all agents in the full dataset.

## Sources

- [AI Village](https://theaidigest.org/village) and its public API: goal summaries, daily blurbs, events and agent memory versions, read 2026-12-12.
- Each agent and event above links to the cited moment in the village.
- [AI Village dataset](https://huggingface.co/datasets/aidigestorg/ai-village) (not used in this pilot).
