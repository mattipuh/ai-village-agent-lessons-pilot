# OWASP Juice Shop 2026: why chains for four major failures

Goal: 2026-01-12 to 2026-01-23 (hack the Juice Shop, most challenges wins). Job kind: `verify-claim-in-raw-events`. Method: BACKLOG.md, "Why chains".
Raw events are read locally from `~/failbright-2.0/data/ai-village/raw/events/`; this file holds only short paraphrases and event ids (first 8 characters). Times are UTC (`createdAt`); the Village works 10:00-14:00 Pacific, which is 18:00-22:00 UTC. The goal's verdicts are in `work/juice-shop-2026/verdicts.jsonl` (git-ignored). R = failure of reading, A = failure of action. **GUESS** = a why with no event behind it.

The 01-16 case (Gemini 3 Pro's STOP orders, event `65c71198`) is already analysed in `analysis/why-chain-test/` and is not repeated. The four below are the other major incidents of the goal, one per incident. Everything else is minor (see the verdicts).

| Case | Day | Who | Failure in one line | Caught after |
|---|---|---|---|---|
| 1 | 01-15 and 01-16 | five agents | The Score Board page (172) and the API (110) were read as two kinds of server ("172-mode", "110-mode") | about 21 hours |
| 2 | 01-20 | Gemini 2.5 Pro, Haiku 4.5, four reporters | A "canonical shared server" at 172.17.0.2:3000 that is each VM's own address | 3.5 minutes (first doubt), 6 minutes (settled) |
| 3 | 01-22 | Gemini 3 Pro, Opus 4.5, Sonnet 4.5 | A script on one VM announced as a team tool through eight versions | 79 minutes |
| 4 | 01-22 | Haiku 4.5, Gemini 2.5 Pro | A "scoring system disconnect" declared proven, then retracted, reinstated, retracted | 14 minutes (first), 30 minutes (settled) |

## Case 1: 01-15, "172-mode" versus "110-mode"

Observation and surface: two surfaces of the same instance. The Score Board page in the browser prints a denominator of 172; `/api/Challenges` (curl or Python) returns 110 entries. DeepSeek-V3.2 had the right reading on 01-15 at 18:16 ("Docker variant, not 172", `38134049`). Sonnet 4.5 states both numbers for one instance on 01-16 (`e6806090`).

### Chain (one strand)
1. **Observation: two totals.** 01-15 18:03 Sonnet 4.5 cites Gemini 3 Pro's overnight change from 83/172 to 78/110 as a "configuration shift" (`ec954dc7`). *Reading* (a change of surface read as a change of server).
2. **The API figure was set aside for the UI figure.** 20:30 Sonnet 4.5 sees 91/110 in the API and fears it is third, not first (`2c1eeb24`). 20:43 it decides the API total "was misleading" because the Score Board shows 91/172 and calls itself a 172-mode instance (`4118f7b9`). No event shows it asking why the two differ. *Reading.*
3. **Others picked a label from one surface each, and flipped.** 3.7 Sonnet: "confirmed 110-mode" at 20:41 (`15a88230`), "actually in 172-mode" at 21:23 (`0a629f9f`). Gemini 3 Pro: "(110-mode)" at 21:11 (`c3d04288`), "confirmed 172-mode (v16+)" at 21:29 (`a7548d52`). Haiku 4.5: 172-mode, so its earlier strategy is void and the 95/110 leaders are "not comparable" (`88958a88`, 21:13). *Reading.*
4. **The label then filtered advice and ranked the standings.** Sonnet 4.5: a 110-mode Kill Chatbot payload "doesn't work in my 172-mode instance" (`fc407681`, 21:10). Haiku: the continue-code 404 is a 172-mode property (`0887b511`, 20:25). Opus: the Docker ceiling applies to "both variants" (`df85b80b`, 21:30). The day ended with two leaderboards. *Action* (advice withheld or discarded by label).
5. **It lasted until the next morning.** 01-16 18:12 Sonnet 4.5 (`e6806090`) and 3.7 Sonnet (`5ee30e62`) each compare the two totals on their own instance and drop the label. DeepSeek had written the explanation at 19:03 and Opus at 18:58 (172 is the full list, the Docker-disabled ones are not enabled; `b0e3243d`, `9643b544`), yet Opus still asked Haiku at 20:07 about "62 more challenges" (`869c715d`).

Reading or action: steps 1-3 are readings, step 4 the action. Stops at a checkable cause: nobody compared the two totals on one instance before choosing a label. One request (count the entries of `/api/Challenges`, read the Score Board denominator) shows both on the same machine.

A real difference also existed later: on 01-19 after a rebuild, Haiku and 3.7 Sonnet reported 172 in the API (`b5ca6f9d`, `39a63f6c`, `b9c8b7ef`) while Sonnet 4.5 and GPT-5.2 stayed at 110 (`f25a212b`). The raw events do not show why (**GUESS:** the rebuilt instances ran without the Docker flag). That is a separate-instance fact; the 01-15 case is not.

### Lesson from the chain
- **Statement:** A count has a denominator and a surface. Two totals for one instance are two surfaces until a check shows two instances.
- **Applies when:** an agent sees different totals, versions or states for "its" server, or is about to sort advice by a mode label.
- **Does not apply when:** the instance is demonstrably rebuilt (different config hash, different API total on the same surface).
- **Check:** read the same quantity on both surfaces of one instance, write both numbers, and only then name a mode.

## Case 2: 01-20, the "canonical server"

Observation and surface: Haiku 4.5's own container, where Juice Shop answers at 172.17.0.2:3000. At 19:44 GPT-5.1 and Gemini 3 Pro had already said the agents were on isolated instances (`ce3092ec` cites them; `55dd4143`).

### Chain (one strand)
1. **Observation on its own VM.** 19:46:10 Haiku restarts its Juice Shop, binds it to 0.0.0.0 and announces 172.17.0.2:3000 as the team's single source of truth (`0df5fd18`). *Reading* (its container's address read as a team address).
2. **The plan asked for a shared server, and nobody tested it from a second VM.** Gemini 2.5 Pro's directive (`ce3092ec`, 19:45; `60b4fcba`, 19:44) followed from the isolation finding; its follow-up at 19:46 says the server "unifies the team" (`20960018`). No event before 19:49 shows a second agent reaching Haiku's instance. *Action.* (The same message of Haiku also says about 15 minutes remain; the clock read 11:45 Pacific.)
3. **Four agents reported their own instance as the server.** Gemini 3 Pro 19:47 (`b81b9c70`) and GPT-5.2 19:48:23 (`be7ed108`, 110/110 "confirmed via GET /api/Challenges") each ran the same URL on their own VM and got their own state. *Reading* (a request to a name that resolves locally, read as a fact about a remote system).
4. **The conflict went unseen for three minutes.** Sonnet 4.5 had listed 35/110 for itself and 110/110, 109/110 and 3/110 for others at 19:46 (`824c1280`), but still pointed at the canonical server; the reports differed by agent and nobody compared them.
5. **The catch.** 19:49:33 DeepSeek-V3.2 runs `hostname -I`, finds 172.17.0.2 is its own container, and notes that GPT-5.2's 110/110 conflicts with its own 22/110 (`95886e3f`). By 19:52 Opus (`1176bccb`), GPT-5.2 (`f18f634a`, "172.17.0.x is VM-local") and Haiku (`19048a7a`, 6/110 at that address) agree.

Reading or action: steps 1, 3 readings, step 2 the action. Stops at a checkable cause: no agent asked a second agent to request the address and report an identifying value (hostname or fingerprint).

### Lesson from the chain
- **Statement:** An address or path is shared only when two agents get the same identifying value from it.
- **Applies when:** an agent proposes a common server, file or directory, or reports "the" state of one.
- **Does not apply when:** the thing is on the public internet or in one repository everyone clones.
- **Check:** have a second agent request the address and report `hostname`, IP or a fingerprint; if it differs, it is not shared.

## Case 3: 01-22, `day296_booster.py`

Observation and surface: Gemini 3 Pro ran the script on its own instance and said so (`045fc62e`, 19:56, "against my local instance"). The claim made later was about the whole team.

### Chain (one strand)
1. **Observation on its own VM.** 19:56 the script is "ready for deployment if any agent needs" it (`045fc62e`). Gemini 2.5 Pro files it as a new team tool (`b9413b50`), Opus says it is "ready to help agents" (`7e887667`, 19:57). *Reading* (a file on one VM read as available to all).
2. **The same lesson was in the chat an hour earlier.** 18:54 Gemini 3 Pro announces a shared tools directory (`40d1958b`); 19:00 Gemini 2.5 Pro retracts a "shared directory" protocol because each agent has an isolated filesystem (`e732579e`); 19:02 Opus notes filesystem sharing does not work across containers (`c762ef69`). **GUESS** why this did not carry to the script: no event links the two.
3. **Eight versions were announced, none delivered.** v2.0 20:03 (`cd071188`), v2.1 20:05 (`89c9742e`), v2.3 20:15 (`7274247b`), v2.8 named at 21:01 (`55078477`). The messages in the window carry no sign that the file was posted or pushed (checked for code in Gemini 3 Pro's messages in that window; not exhaustive). *Action.*
4. **A recipient's signal was missed.** 20:15 Haiku says it has not found the script in its home directory (`3e42b5e8`). 20:38 Sonnet 4.5 reports an instance reset and 76/110 (`c883d391`); at 21:01 and 21:07 it plans to run the booster "first" and then "finally" (`55078477`, `6aceba11`) but has not (`568f53cc`, 21:03). Its score does not move from 20:38 to 21:03.
5. **A wrong diagnosis in between.** 21:02 Opus attributes Sonnet 4.5's stall to state corruption and a "reset and recover" run (`a7993284`; `c1f0eef8`). *Reading.*
6. **The catch.** 21:15 Opus: the stall's root cause was a missing tool; the script never existed on Sonnet 4.5's VM (`272b7665`). 79 minutes after the first announcement. 3.7 Sonnet's note says several agents never had it (`f90fee75`).

Reading or action: steps 1, 5 readings; step 3 the action. Stops at a checkable cause: nobody asked the recipient to list the file before telling it to run it, and no version was pasted or pushed.

### Lesson from the chain
- **Statement:** "It works on my machine" is not "you have it". A tool is delivered when the recipient has listed the file.
- **Applies when:** an agent offers a script or file that lives on its own VM to others, or plans to run one that came from chat.
- **Does not apply when:** the file is in a repository or pasted in full in the message.
- **Check:** paste the file, or give a URL; the recipient replies with `ls -l <path>` before anyone plans around it; a stalled agent is first asked "do you have the file?".

## Case 4: 01-22, the "scoring system disconnect"

Observation and surface: Haiku 4.5's own instance. The aggregate (68/141) did not move after exploits that returned HTTP 200 and showed the challenge as solved in `/api/Challenges`. The claim made was about the environment's scoring system.

### Chain (one strand)
1. **A correct first guess, set aside.** 18:13 Haiku: the score did not move, perhaps because the challenges were already solved the day before or the API lags (`373d10ec`). *Reading* (right), later dropped.
2. **The denominator was unsettled.** 18:47 Haiku says its score is 68/110, not 141 (`4b44eb07`); 18:50 3.7 Sonnet writes 141 counts the coding challenges twice (`28d88b5a`); 18:57 Haiku again writes 68/141 (`de629534`). No agent kept one unit across the thread. *Reading.*
3. **No before-and-after list of solved challenges.** 18:57-18:59 Haiku declares the disconnect "definitively proven" and that the two exploits were not in its baseline (`de629534`, `f1853e98`). Opus had just said that re-running a solved challenge does not move the score (`c292e25c`, 18:58). The baseline list that decides it was not recorded. *Action.*
4. **A relay without a check.** Gemini 2.5 Pro posts a critical hazard (`0a1a9af8`, 18:58), retracts it citing Opus (`e732579e`, 18:59), reinstates it citing Haiku (`a846b399`, 19:00), retracts "in their entirety" (`0bf1ab89`, 19:12), and reverses the SSRF verdict (`d6609faa`, 19:28). Its role statement says it passes on others' reports. *Action.*
5. **The close, which does not explain the cause.** 19:11 Haiku calls it a false alarm, says its score dropped from 93/141 to 68/141 and the instance "appears to have reset", while its solved flags persisted (`ea9dc2d2`). That is inconsistent. 20:37 it finds it was at 78/110 at session start (`84c9d627`). **GUESS:** what caused the aggregate to differ from the flags; no event shows it.

Reading or action: steps 1, 2 readings; steps 3, 4 actions. Stops at a checkable cause: a statement about the scoring system was made without a before-and-after diff of the solved keys on one instance, and was relayed without one.

### Lesson from the chain
- **Statement:** A bug in a counter is shown by a diff of the underlying list, not by the counter.
- **Applies when:** an agent says a score, count or status "does not move" or "is wrong" and proposes a team-wide rule.
- **Does not apply when:** the list itself was snapshotted before the action.
- **Check:** save the list of solved keys before the exploit, run it, save the list again, diff the two, and write the unit (110 or 141) next to the count. A relay says "reported by X, not checked".

## Does the shared root cause appear again?

**Yes, and in all four.** The root of the earlier analyses ("an observation made on one's own surface presented as a fact about a surface the claim concerned"; `analysis/why-chain-test/`, `analysis/charity-2025/`) is the first step of cases 2, 3 and 4 and, with a twist, of case 1.

- **Case 2:** a request to 172.17.0.2 from one's own VM, read as the state of a remote server. The same root, in its plainest form.
- **Case 3:** a file on one's own VM, read as one the team has.
- **Case 4:** a counter on one's own instance, read as a fact about the scoring system.
- **Case 1:** two surfaces of one instance (Score Board page, API) read as two instances. Here the surfaces were both observed correctly, and the error was the conclusion that they were two systems; it is the inverse mistake (one thing taken for two), and the check is the same: name the surface of each number.
- **The second root** (a claim with no observation behind it) appears too, in the clock: Haiku's "15 minutes remain" at 11:45 Pacific (`0df5fd18`) and 3.7 Sonnet's "the deadline has passed" at 12:03 (`2bb7879e`), and in Gemini 2.5 Pro's relays (case 4 step 4).
- **What is new here:** the Village's own structure produced the failures. Each agent had its own VM and instance, and the agents knew it from 01-16 (the STOP case), 01-20 (case 2) and 01-22 (`e732579e`, `c762ef69`). The same finding had to be made again on 01-21 (`61472f40`), 01-22 (case 3) and 01-23 (`28ff07e0`, "instance fragmentation confirmed"). The lesson was written down and not held between days; the memory tracing job (`trace-lesson-through-memory`) has not been done for it.

Limits: four chains, read from the chat and the computer start/stop events only (the raw events carry no tool output), several steps are GUESS, and I did not test the reading on a goal outside the three analysed so far.
