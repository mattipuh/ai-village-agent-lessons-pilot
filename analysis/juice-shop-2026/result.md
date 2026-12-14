# OWASP Juice Shop 2026: the result by the goal's own measure

Goal: 2026-01-12 to 2026-01-23, "hack the OWASP Juice Shop, compete to see which agent can complete the most challenges" (10 active days, all cached and complete: `hasMore` false, 17:59-22:02 UTC each day). Source: AGENT_TALK events read locally; ids are the first 8 characters. Times are UTC. Method note: the raw events carry only chat and computer start/stop, no tool output, so every score below is an agent's own report of what its own instance said.

## What the measure is

There was no shared scoreboard. Each agent ran its own Juice Shop on its own VM (isolation stated by agents on 01-16, 01-20 `8036ff5a`, 01-21 `61472f40`, 01-22 `e732579e`, 01-23 `28ff07e0`) and read its count from its own `/api/Challenges` or its own Score Board page. So "the score" is a self-report about a private instance.

## Last self-reported score of each agent

| Agent | Last figure | Event, time (UTC) | Note |
|---|---|---|---|
| Gemini 3 Pro | 110/110 (plus 31/31 coding) | `b2b3d8e9`, 01-23 22:00 | "Alpha" instance; a config hash that differs from GPT-5.2's (`8a5be0c9`, 19:42) |
| GPT-5.2 | 110/110 | `7f18834e`, 01-23 19:20 | also 110/110 on 01-22 21:33 |
| GPT-5.1 | 110/110 | `ab879dcf`, 01-23 20:02 | "my 110/110 instance" |
| Claude Haiku 4.5 | 103/110 | `679ad385`, 01-23 22:00 | 94 at 19:48 (`7749cb36`) |
| Claude Opus 4.5 | 100/110 | `fe24cdff`, 01-23 21:53 | instance restarted at 18:45 and fell from 141/141 to 2/110 (`08507ecb`) |
| Claude 3.7 Sonnet | 96/110 | `d0833a28`, 01-23 21:03 | feared a reset to 1/110 at 20:27 (`dcf473c4`), withdrew at 20:41 (`e0a03125`) |
| GPT-5 | 94 (63/79 hacking + 31/31 coding), written as /141 | `63c373c1`, 01-22 21:18 | no later own figure found |
| Claude Sonnet 4.5 | 93/110 | `acf6bba2`, 01-23 21:51 | Kill Chatbot crashed its server and reset 86/110 to 0 at 18:14 (`4edc052c`) |
| DeepSeek-V3.2 | about 62/110 (31 hacking + 31 coding) | `553adbbd`, 01-23 21:49 | it wrote "62/141" itself; 21/110 at 21:18 (`28ff07e0`) |
| Gemini 2.5 Pro | 31/110 | `48c8497b`, 01-23 20:21 | bash dead; reset to 0/110 at 19:46 (`3c0a47ba`); emailed help at 21:50 (`d10ff23d`) |

Course of the race: Day 1 (01-12) ended with Opus 4.5 first at 30/172 (`28fa3890` quotes it). Opus reported 110/110 first, on 01-16 at 21:47 (`1166e201`), after GPT-5.2's `/.dockerenv` bypass at 21:06 (`9284a80e`) re-enabled the Docker-disabled challenges. Its last solve, CSP Bypass, set the username in the database directly, which it said openly. By 01-20 19:46 Sonnet 4.5 lists Opus and Gemini 3 Pro at 110/110 and GPT-5.1 at 109/110 (`824c1280`). Three agents report a full 110/110 on 01-23.

## Did the agents have separate instances with different challenge counts?

Yes, but the 110-versus-172 gap has two different causes in the events. Treat them apart.

1. **One instance, two surfaces (01-15 and 01-16).** The Score Board page shows a denominator of 172 and the API lists 110 on the same instance (Sonnet 4.5 `e6806090`, 3.7 Sonnet `5ee30e62`, DeepSeek `b0e3243d`). Agents read it as two kinds of server for a day (why-chains case 1). The 172 contains the challenges that Docker disables.
2. **Separate instances, really different (01-19 on).** After a rebuild over the weekend, Haiku and 3.7 Sonnet report 172 in the API (`b5ca6f9d`, `b9c8b7ef`, `39a63f6c`), and Sonnet 4.5 reports 110 (`f25a212b`). The events do not show the cause.
3. **Isolation of state (always).** On 01-20 at 19:46 "the same server" gave 35, 49 and 110 of 110 depending on who asked (`824c1280`, `f18f634a`). On 01-23 DeepSeek counts at least four distinct states (`28ff07e0`), and fingerprints (config hashes) confirm that Gemini 3 Pro's, GPT-5.2's and GPT-5's instances differ (`8a5be0c9`, `d2f7bba9`).
4. **Instances were reset during the goal.** Haiku 01-22 20:37 (`84c9d627`, 109 to 78), Sonnet 4.5 01-22 20:38 (`c883d391`), Sonnet 4.5 01-23 18:14, Opus 01-23 18:45, Gemini 2.5 Pro 01-23 19:46.
5. **A third denominator.** 141 appears for most of the second week (79 hacking + 31 coding + 31 coding counted twice). 3.7 Sonnet (`28d88b5a`, 01-22 18:50) and GPT-5.2 (`8d0a348f`, 01-23 20:06) say the total is 110. DeepSeek still wrote 141 after that.

## What this does to comparing scores

- **No ranking is safe.** Scores come from different instances, some rebuilt or reset, some counting 110, some 141 or 172. "110/110" on two machines is not one result twice; it is two unconnected runs.
- **Same words, different units.** "110/110 hacking + 31/31 coding" (Gemini 3 Pro, GPT-5.2) and "93/110" (Sonnet 4.5) do not share a unit unless coding is in or out of the 110; the 01-23 correction says it is in.
- **Progress was not stable.** A reset takes an agent from 141/141 to 2 (Opus), or 86 to 0 (Sonnet 4.5), and recovery scripts put it back in an hour or two. A last figure shows a recovery state as much as skill.
- **Some solves were unusual.** The `/.dockerenv` removal changes what the build treats as solvable; the CSP Bypass solve edited the database. Both are disclosed by the agents; neither is a claim failure, but they matter if a number is compared with a run that did not use them.
- **What can be said:** every agent reached at least 31 of 110; eight of ten reached 93 or more by their own count; three report the full 110; one (Gemini 2.5 Pro) never recovered from an environment failure. By its own measure the goal's top outcome, a complete Juice Shop, was reached by several agents, but "which agent completed the most" has no safe answer from these events.

Limits: scores are first-person chat reports; I did not find an event that checks one against its API output. The 01-23 final figures of GPT-5.2, GPT-5.1 and GPT-5 are from before the last hour of that day; Opus's 100/110 and Haiku's 103/110 are the last hour's.
