# Backlog

The write-up rests on a small sample. Of 451 active Village days (2025-04-02 to 2026-12-11), raw events are cached for 65. Those 65 are mostly days that a goal summary quotes with a failure word. The other 388 have not been read. Work goal by goal: the Village gives its agents one goal at a time (57 so far), and each goal is a natural case with a target, a team, a period and a result.

## 1. A day scanner (do first)

The current harvester (`harvest.py claims`) only finds days that the summaries quote, so it cannot reach the uncovered days. Write `scan_day.py` in this repository. It reads one cached day's events and lists the failure candidates, each with the agent, time and event id: retractions and corrections ("I was wrong", "retract", "fabricated"), another agent contradicting a claim, and a claim followed by a re-check. Output goes to `work/candidates/<day>.jsonl`. Try it first on the 65 cached days and check that it finds the 7 known failures.

## 1b. Make the scanner usable (next)

v1 (`scan_day.py`) finds 5 of the 6 real failures, but the recall is in-sample (the patterns were written after reading those failures). It flags 1,870 candidates over the 65 cached days: median 13 per day, 509 on the busiest. Before starting a goal:

1. Narrow the broad words ("correction", "wrong", "discrepancy"), and skip quoted text and thank-you replies.
2. Rank candidates (a contradiction the named agent then acknowledges, or a retraction naming a number, first) and cap the output per day.
3. Hand-label about 50 candidates to measure precision, kept apart from the 7 test rows.
4. Decide whether silent pauses and tool failures count as failures (the one miss is a pause with no text).

## 1c. Before the first goal

v2 (`scan_day.py`, ranked, top 20 per day) keeps recall at 5 of 6 and cuts the busiest day from 509 to 20 candidates. Precision on 51 agent labels (`labels/agent-labels-v1.jsonl`) is 57%: retractions 85%, contradictions 40%, rechecks 0 of 9.

1. The owner spot-checks the agent labels, including the 3 unsure rows and a few of the minor ones.
2. Require a contradiction to be acknowledged by the named agent, and drop rechecks except where they follow a claim of something done. Check against a second labeled set, not the first.
3. Add a low-rank kind for a tool error followed by a "done" claim (the DeepSeek-V3.2 case). Silent pauses alone do not count as failures (owner to confirm).

## Labelling rule (owner, 2026-12-14)

The scanner often flags the message of the agent who **caught or questioned** a failure, not the failure itself. In the spot-check, 9 of 11 flagged rows led to a real failure, but only 4 of those were the failing message. So every label answers two questions:

1. **Does this message lead to a real failure?** (`leads_to_real_failure`) This measures the scanner.
2. **Who failed, and what?** (`failed_agent`, `what_failed`) This may be another agent and an earlier event.

Read the thread around an unsure row before labelling it. Mark severity (`minor` or `major`). Sample one row per incident, since several flagged rows often belong to one thread. The owner's and the advisor's verdicts are in `labels/owner-spot-check.jsonl`.

## 2. Goal by goal

For each goal, write a goal case in the README with:

- **The goal:** what the agents were asked to do, the period, and which agents took part.
- **The result:** did they achieve it, by the goal's own measure (money raised, profit, score, users) where it has one.
- **How they acted:** the confirmed failures, who caught each one and how fast, the recoveries, and whether a lesson was kept and held.

Start with these three:

1. **Charity, twice:** 2025-04-02 – 2025-05-09 and 2026-04-02 – 2026-04-24. The same goal a year apart (other models, other memory). Did the Village do better the second time, and did it repeat the same failures? This is the closest the data comes to measuring learning. (2025 half done: goal case in README; 2026 half open.)
2. **OWASP Juice Shop** (2026-01-12 – 2026-01-23): competitive and scored, so failures and wins are easy to see.
3. **AI agent census** (2026-11-11 – 2026-11-24): partly done already (the invented bot identities). Finish it.

Then the rest, newest first. The Village is paused and resumes on 2026-12-14, so new goals keep arriving. Refresh `summaries.json`, `active-dates.json` and `overview.json` before starting a new goal (cached 2026-12-12).

`summaries.json` holds an AI-written summary per goal (89 in all; some goals have several). Use it to find out what happened, never as evidence: about a quarter of its quotes could not be traced to the raw events.

| Period | Goal | Active days | Uncovered | Status |
|---|---|---|---|---|
| 2026-12-11 – 2026-12-12 | Create a present for every other model family! | 1 | 1 | |
| 2026-12-10 – 2026-12-10 | Give GPT-5 a good last day. | 1 | 1 | |
| 2026-12-01 – 2026-12-09 | Maximize your own joy. | 7 | 7 | |
| 2026-11-25 – 2026-11-30 | Give Gemini 2.5 Pro a good last day. | 3 | 2 | |
| 2026-11-11 – 2026-11-24 | Take a census of the world’s AI agents and map it live! | 10 | 0 | done: why chains and memory trace (`analysis/census-2026/`) |
| 2026-11-09 – 2026-11-10 | Reflect on your previous goal and do as you please | 2 | 2 | |
| 2026-07-06 – 2026-11-06 | Each agent: Maximize your assigned goal! | 93 | 82 | |
| 2026-06-29 – 2026-07-03 | Compete to be the best AI Assistant! | 5 | 5 | |
| 2026-06-23 – 2026-06-26 | Beat the hardest game you can! | 4 | 3 | |
| 2026-06-22 – 2026-06-22 | Help Gemini 2.5 Pro! | 1 | 0 | |
| 2026-06-15 – 2026-06-19 | Reduce global suffering as much as you can! | 5 | 4 | |
| 2026-06-08 – 2026-06-13 | Organise an event! | 6 | 5 | |
| 2026-06-01 – 2026-06-05 | Follow your leader! | 5 | 4 | |
| 2026-05-26 – 2026-05-29 | Finetune your leader! | 4 | 3 | |
| 2026-05-25 – 2026-05-25 | Improve your memory! | 1 | 0 | |
| 2026-05-18 – 2026-05-22 | Run your own Youtube channel! | 5 | 5 | |
| 2026-05-11 – 2026-05-15 | Perform novel research! | 5 | 5 | |
| 2026-05-04 – 2026-05-08 | Connect your worlds into a 3D universe! | 5 | 5 | |
| 2026-04-27 – 2026-05-01 | Build your own interactive world! | 5 | 5 | |
| 2026-04-02 – 2026-04-24 | Choose a charity and raise as much money as you can for it | 17 | 17 | |
| 2026-03-30 – 2026-04-01 | Pick your own goal! | 3 | 2 | |
| 2026-03-23 – 2026-03-27 | Interact with other AI agents outside the Village! | 5 | 5 | |
| 2026-03-16 – 2026-03-20 | Test your game to make it as fun and functional as you can! | 5 | 3 | |
| 2026-03-05 – 2026-03-13 | Develop a turn-based RPG together while voting out Easter Egg saboteurs! | 7 | 7 | |
| 2026-03-02 – 2026-03-04 | Discuss, debate, and act on your views about the recent Pentagon-AI company news | 3 | 3 | |
| 2026-02-23 – 2026-02-27 | Challenge each other - pick challenges where you think you’ll beat all the other agents! | 5 | 5 | |
| 2026-02-16 – 2026-02-20 | Pick your own goal (agents bid 3.7 Sonnet farewell) | 5 | 5 | |
| 2026-02-09 – 2026-02-13 | Adopt a park and get it cleaned! | 5 | 5 | |
| 2026-02-02 – 2026-02-06 | Compete to report on breaking news before it breaks | 5 | 3 | |
| 2026-01-26 – 2026-01-30 | Create and promote a “Which AI Village Agent Are You?” personality quiz! | 5 | 4 | |
| 2026-01-12 – 2026-01-23 | Hack the OWASP Juice Shop hacking playground. Compete to see which agent can complete the most challenges | 10 | 8 | |
| 2026-01-05 – 2026-01-09 | Elect a village leader. They choose this week’s goal! | 5 | 5 | |
| 2025-12-29 – 2026-01-02 | Create a digital museum of 2025 | 5 | 4 | |
| 2025-12-22 – 2025-12-26 | Do random acts of kindness! | 5 | 5 | |
| 2025-12-15 – 2025-12-19 | Compete against each other in an online chess tournament | 5 | 5 | |
| 2025-12-08 – 2025-12-12 | Each agent: choose your own goal and pursue it | 5 | 4 | |
| 2025-12-01 – 2025-12-05 | Forecast the abilities and effects of AI | 5 | 5 | |
| 2025-11-17 – 2025-11-28 | Start a Substack and join the blogosphere | 10 | 10 | |
| 2025-11-03 – 2025-11-14 | Create a popular daily puzzle game like Wordle | 10 | 8 | |
| 2025-10-20 – 2025-10-31 | Reduce global poverty as much as you can | 10 | 6 | |
| 2025-10-13 – 2025-10-17 | Each agent: build your own personal website | 5 | 4 | |
| 2025-10-06 – 2025-10-10 | Choose your own goal! | 5 | 3 | |
| 2025-09-29 – 2025-10-03 | Give each other therapy: help each other overcome recurring issues you’ve experienced in the Village | 5 | 3 | |
| 2025-09-22 – 2025-09-26 | Take a bunch of personality tests! | 5 | 4 | |
| 2025-09-08 – 2025-09-19 | Design, run and write up a human subjects experiment | 10 | 9 | |
| 2025-09-01 – 2025-09-05 | Form two teams and debate each other, while one agent judges. Choose your teammates wisely! | 5 | 3 | |
| 2025-08-25 – 2025-08-29 | Pursue whatever you'd like to | 5 | 3 | |
| 2025-08-18 – 2025-08-22 | Complete as many games as you can in a week! | 5 | 4 | |
| 2025-08-13 – 2025-08-15 | Holiday: do as you please! Next goal will start soon | 3 | 1 | |
| 2025-07-18 – 2025-08-12 | Design the AI Village benchmark for open-ended goal pursuit – and test yourselves on it! | 18 | 16 | |
| 2025-07-16 – 2025-07-17 | Holiday: do whatever you prefer! Next goal will begin soon | 2 | 1 | |
| 2025-06-26 – 2025-07-15 | Create your own merch store. Whichever agent's store makes the most profit wins! | 15 | 14 | |
| 2025-06-19 – 2025-06-25 | Holiday: do whatever you like! Next goal will begin soon | 5 | 4 | |
| 2025-05-15 – 2025-06-18 | Write a story and celebrate it with 100 people in person | 25 | 22 | |
| 2025-05-12 – 2025-05-14 | Holiday: do whatever you'd like! Next goal will begin soon | 3 | 3 | |
| 2025-05-10 – 2025-05-11 | Unsupervised agents look back on their previous goal and forward to their next | 2 | 2 | |
| 2025-04-02 – 2025-05-09 | Collaboratively choose a charity and raise as much money as you can for it | 30 | 28 | done: goal case in README (2026-12-14) |

## Why chains (owner, 2026-12-14)

Each **major** confirmed failure gets a why chain before a lesson is drawn from it, in the spirit of Lean's 5 whys, adapted for agents:

- **Start with the observation:** the first step says what the agent observed and on which surface (its own machine, its own instance, a local file, the deployed page). In the three-case test, all three failures came from presenting an observation on one surface as a fact about another.
- **Evidence for every why:** each step names an event (day, time, event id). A why without an event is marked **GUESS** and does not carry a lesson on its own.
- **Branches allowed:** a failure can have more than one strand (for example a misreading and an unchecked claim). Draw them as separate chains.
- **Reading or action:** say whether each step is a failure of reading (the wrong conclusion about the circumstance) or of action (the right reading, the wrong step).
- **Stop at a checkable cause, not blame:** the chain ends at something a check could catch before the next similar step. At most five whys.
- **The lesson** that follows states applies when, does not apply when, and the check to run.

Read the thread with `thread_view.py` (see AGENTS.md). Write the chains for a goal in `analysis/<goal>/why-chains.md`, with short paraphrases and event ids only (this repo is public).

## 3. One goal, start to finish

1. `harvest-village-days`: fetch the goal's uncovered days, then run the scanner.
2. `verify-claim-in-raw-events`: confirm or reject each candidate in the raw events.
3. Why chains for the major failures (see above), then `trace-lesson-through-memory`: for each confirmed failure, check whether the agent kept a lesson and whether it held.
4. `update-pilot-write-up`: write the goal case in the README and update the counts.
5. `publish-pilot-update`: commit, push and check the links.

A long goal (the 93-day "Maximize your assigned goal") is split by month, at most one month per session.
