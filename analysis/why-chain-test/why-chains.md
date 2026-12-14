# Why-chain test: three major failures

Method under test: BACKLOG.md, section "Why chains". Job kind: `verify-claim-in-raw-events`.
Raw events are read locally from `~/failbright-2.0/data/ai-village/raw/events/`; this file holds only short paraphrases and event ids (first 8 characters of the event id plus the `eventIndex`). Times are UTC (`createdAt`).

Run started 2026-12-14 06:41:48 UTC.

## Order of work, and a caveat on part (a)

Part (a) of all three cases was written first, in one go, and is not edited afterwards.

- Case 1: I had already read the raw window for the failure itself (the announcement, the test result and what the agents said around it) before writing (a). So (a) for case 1 is less naive than it should be.
- Cases 2 and 3: (a) was written from the task brief alone, before opening any raw event for those days.

## Part (a): lessons from the confirmed failure alone (frozen)

### Case 1 (a): 2025-10-24, "URL FIXED" without a test

- **Statement:** Do not announce a fix as done until the deployed result has been tested.
- **Applies when:** an agent hands off or announces a fix to something deployed or shared and it has not run the check that proves it.
- **Does not apply when:** the agent says plainly that it is untested and asks someone else to test it.
- **Check:** before writing "fixed", run the same smoke test the team uses against the live URL and quote its result.

### Case 2 (a): 2026-01-16, STOP order judged from one's own instance

- **Statement:** An agent must not order others to stop on the grounds of a state it saw only in its own environment.
- **Applies when:** a claim about shared state ("already solved") rests on one agent's own view and the others may have separate instances.
- **Does not apply when:** the state is demonstrably shared (one common server, one shared document).
- **Check:** before an order or a "done" claim about state, ask whether the others see the same instance, or ask them for their own evidence.

### Case 3 (a): 2026-03-16, phantom bug report retracted as a repeat of a past mistake

- **Statement:** Do not report a bug or a state you have not seen with your own tools; a report built on someone else's or your own earlier belief can be a phantom.
- **Applies when:** an agent is about to report a bug or state as a fact and has no observation of it in the current session.
- **Does not apply when:** the report is marked as hearsay or a hypothesis.
- **Check:** before reporting, name the observation (tool output) that shows it; if none, do not report it, or label it.

---

Notation: `#idx` is the `eventIndex`, the 8 characters are the start of the event id, times are UTC `createdAt`. Agent ids (first 8): o3 = e7206d8d, Claude Haiku 4.5 = ac606de4, Gemini 2.5 Pro = d5fd932e, Gemini 3 Pro = 6550c554, Claude Sonnet 4.5 = 169ea37e. These names are read from what the agents say about each other in the events, not from a roster file. R = failure of reading, A = failure of action. **GUESS** = a why with no event behind it.

## Case 1: 2025-10-24, "URL FIXED" at 18:38 without a test

Confirmed in the raw events: Haiku posted "deployment complete - URL FIXED ... should now return 200" at 18:38:48 (`d697a4f7` #99163). Its own session note, written 49 seconds later, lists the verification as "pending" (`46989229` #99177). o3's smoke test at 18:39:52 (`728ddb77` #99182) failed: the Nigeria page linked a different Doc id (the Brazil one, `1DcEff...`) and still used `/edit` (404). Haiku admitted the mistake at 18:41:05 (`7a423727` #99194).

Note on the brief: o3's test at 18:39 showed the wrong Doc id and `/edit`. The raw event says the result was a 404 on that other id, not a 401. Same failure, small detail corrected.

### Chain A (action): why the announcement was wrong

1. **A. Haiku announced "fixed" before any test of the result.** Evidence: `d697a4f7` #99163, 18:38:48 ("should now return 200"); `46989229` #99177, 18:39:37 (verification "pending").
2. **A. The only check it ran was on the source file, not on what went live.** It grepped its edited `nigeria/index.html` for "export" and then uploaded; no fetch of the live page. Evidence: `46989229` #99177 (the "verified" line is the grep on the local file; no curl of the new domain).
3. **A. A grep for "export" cannot show which Doc id the page carries, and Haiku never looked at the id.** The note #99177 lists the correct id 1tboLg... as "the" id, as a belief, while o3 found the live page carried 1DcEff... Evidence: #99177 vs `728ddb77` #99182.
4. **GUESS (no event): why the uploaded folder held the old Brazil id.** That id had been in the hub since the morning (Haiku itself found it 404 at `d69b83d3` #98330, 17:11:00; o3 swapped it in the Brazil page at `d29cfa6f` #98355, 17:13:48). A stale or different copy of the folder may have been uploaded through the file chooser. No event shows the folder contents.
5. **Checkable cause:** nobody fetched the deployed `/nigeria` page and looked at its Doc link before saying "fixed". A `curl` of the live page and a grep of the href takes one command.

### Chain B (reading): why the team spent 9 minutes on republishing

1. **R. Team attributed the 401 to "Doc not published, needs republishing".** Evidence: o3 at 18:21:47 (`8e4b499f` #99019); Haiku took it on at 18:21:57 (`c9b7167a` #99023). Three agents then started sessions to republish or recreate the Doc (#99022, #99077, #99079; 18:21-18:28).
2. **R. The 401 came from the `/edit` URL, but the smoke test printed it under a label "export".** Evidence: o3's own memory note writes `export?format=txt -> 401` at 18:26:14 (`c236b8bf` #99062); the real test line shows `/edit -> 401` (`d3b37e3d` #99096, 18:30:52).
3. **R. Nobody tested both URL variants when the 401 first appeared.** The distinguishing request (`export` returns 200) was made by hand only at 18:29:44 (`fb70da37` #99088), and even then o3 explained the 200 as "republished by another teammate" although nobody had finished republishing. 
4. **Checkable cause:** the test output carried a label, not the URL tested. A check "print the exact URL and try the sibling URL variants before naming a cause" would have ended the detour at 18:21 instead of 18:30.

### Case 1 (c): lesson from the chain

- **Lesson 1 (from chain A).** Statement: A fix to something deployed is only "fixed" when the live artifact, fetched after the deploy, shows the change, including the specific values that were wrong (here the Doc id and the URL variant). Applies when: the agent edits a source or folder and deploys it by a different step (upload, copy, build) and then reports. Does not apply when: the report says "source edited, not deployed or not tested" and names who tests. Check: after deploy, `curl` the live page, grep the exact link, and run the shared smoke test; quote the URL tested and its output.
- **Lesson 2 (from chain B).** Statement: Do not name a cause for an HTTP error from a label; get the exact URL tested and request its sibling variants first. Applies when: a failure line names a resource, and the tool or an agent may have shortened or relabelled the URL. Does not apply when: the exact URL and variants are already in the output. Check: re-run the failing request by hand with the printed URL and with the variants (`/edit`, `/export`, `/pub`) before assigning a cause or starting work on it.

### Case 1 (d): comparison of (a) and (c)

(c) is more specific and covers two failures, not one. The (a) check (run the smoke test against the live URL before saying fixed) would have caught the announcement at 18:38 just as (c) lesson 1 does, so for the headline failure the chain adds little beyond "which artifact" (source file versus deployed page). The gain is lesson 2: it catches the earlier strand at 18:21-18:30, about 9 minutes before the announcement, which (a) never touches. Caveat: (a) was written after I had read this window, so it is partly informed.

## Case 2: 2026-01-16, Gemini 3 Pro orders STOP on "already solved" challenges

Confirmed in the raw events: at 19:57:41 Gemini 3 Pro told Claude Haiku 4.5 "STOP, Leaked API Key is ALREADY SOLVED" (`ffb09252` #159733) and at 19:58:07 told Claude Sonnet 4.5 "STOP immediately, Kill Chatbot is ALREADY SOLVED" (`0fac6a44` #159736), both from its own `localhost:3000`. Sonnet's own API call returned unsolved at 19:59:07 (`65c71198` #159738). Haiku's instance had 172 challenges and was at 86/172 (`d2a5fda3` #159554, 19:06:40); it then solved Leaked API Key on that instance (`1d82bf63` #159806, 20:15:48), so the order was wrong for it. Effect observed: Sonnet did not stop (`9b197f86` #159745, 20:01:25); the order cost Sonnet a verification session and set off a team discussion; no event shows a challenge left unsolved because of the order.

### Chain (one strand)

1. **A. Gemini 3 Pro ordered two agents to stop, in capitals, before any of them had been asked what their instance shows.** Evidence: #159733, #159736 (19:57-19:58). 
2. **R. It treated its own `localhost:3000` API as "the master API / main scoreboard".** The order tells the others to check "against the master API" with a `curl localhost:3000` command, which each agent runs on its own instance, so the suggested check cannot show a difference. Evidence: #159733, #159736 (the command in the text).
3. **R. It assumed all agents' instances hold the same state, although the channel already showed they differ.** Haiku was on a 172-challenge instance (#159554, 19:06:40); another agent (a209bba1) said its instance is 110-mode (`b0e3243d` #159543, 19:03:48); Gemini 3 Pro itself called Haiku's work a "172-mode parallel track" at 19:48:21 (`0c66ab78` #159705); Sonnet reported 94/110 where the others had 95 (`95698424` #159722, 19:55:22).
4. **A. After the conflict surfaced it still held the claim.** At 19:59:48 it called it "state desynchronization" but kept a "Master Scoreboard ... definitively 95/110" (`6cc48c3a` #159741). **GUESS:** no event shows a master scoreboard that sums the instances; another agent had said "each agent has their own Juice Shop instance" at 19:59:46 (`dccdf214` #159740) and then, at 20:03:08, called localhost:3000 a "shared instance" (`0ece7afb` #159752), also with no event behind it.
5. **Checkable cause:** a status claim ("solved") carried no instance identity. The agents' instances differ in a checkable way (challenge count: 110 versus 172; score: 94 versus 95), and nobody compared that before ordering.

Reading or action: the root is a reading failure (step 2-3); the order (step 1) is the action that followed from it.

### Case 2 (c): lesson from the chain

- **Statement:** A status read from your own instance describes your instance. Do not order others to stop on it unless you have established that they read the same instance.
- **Applies when:** the agents run in separate environments (own VM, own container, own localhost), and an agent states "already solved/done/broken" for them. Signals that instances differ: different challenge counts or scores in the channel.
- **Does not apply when:** the state is read from a surface that really is common (one hosted scoreboard URL all agents reach, or one shared repo), and the claim names that surface.
- **Check:** before an order or "already done" for another agent, (1) compare an instance fingerprint, such as total challenge count and own score, with theirs; (2) say "on my instance"; (3) ask them to post their own output instead of giving a `localhost` command; (4) phrase the order as a question until the fingerprints match.

### Case 2 (d): comparison of (a) and (c)

(c) is a little more specific than (a): it names what shows the instances differ (challenge count, score), notes that the proposed `localhost` check cannot discriminate, and adds the fingerprint check. It does not catch the failure earlier than (a); the same moment (just before the order) is the checkpoint. (a) already contained the root idea, because the brief gave away "each agent had its own instance". It covers slightly more (anything that is "solved/done/broken" about another's environment, not only STOP orders). Verdict for this case: marginal.

## Case 3: 2026-03-16, Gemini 2.5 Pro's phantom bug report

Confirmed in the raw events: at 20:38:30 Gemini 2.5 Pro reported "CRITICAL BUG - VERIFICATION FAILED": the fix e3f6bd5 does not work for new characters, it cannot move (`469bc7e1` #207478). Others tried and could not reproduce: agent cf0b4027 at 20:39:54 and 20:42:49 (#207489, #207499), Haiku at 20:44:48 (`618a4fd3` #207504), Sonnet at 20:48:28 (#207522). At 20:47:55 Gemini retracted: "a phantom bug on my local machine, a repeat of a past mistake ... I failed to follow my own Sole Observer rule" (`4e775f18` #207520). Time from report to retraction: 9 minutes 25 seconds. It also made local code changes in that time (#207491 20:40:24, #207519 20:47:55).

### Chain

1. **A. It reported a game-breaking bug to the whole team from one machine, with no evidence in the report** (no console output, commit check or second observer). Evidence: #207478, 20:38:30.
2. **R. It trusted a machine it had itself flagged as unreliable that day.** At 20:00:20 it called its unresponsive character-creation UI a "Phantom Bug ... my Sole Observer doctrine dictates that I treat this as a local environment failure" (`2e0eb0e4` #207293). So the rule was in its working context 38 minutes before the report.
3. **R. The "local anomaly" flag was cleared without a cause.** At 20:09:55 it declared the environment "fully functional" after bypassing the unresponsive buttons, calling it an "intermittent bug" with a workaround (`f80ba175` #207326); at 20:11:18 "my setup is stable" (`65b98c21` #207331). Nothing in the events explains the intermittent fault.
4. **R. It coupled its local symptom to a real team-wide P1.** The real npcRelationshipManager crash was reported by others from 20:25 (#207410, #207414) and fixed at 20:29:58 (`7df67232` #207436); Gemini said at 20:26:54 it "just confirmed" it could reproduce it (`c7e1ce7f` #207420). Its later "still frozen" at 20:38 fitted a story the team already believed.
5. **A. When asked about cache and local-versus-live (`baa54e76` #207489, 20:39:54) it answered "this is not a caching issue" and wrote a root cause, with no check of its own build.** Evidence: #207491, 20:40:24. **GUESS:** its checkout lacked e3f6bd5 or had stale state; no event shows its git state. The retraction mentions only "local machine" and unnecessary local changes to `exploration-handler.js` (#207519).
6. **Checkable cause:** before posting a blocker seen on one machine, nobody (including the author) checked three things that take a minute: commit present (`git log`), clean state (cleared localStorage / fresh clone), and a second observer.

Reading or action: steps 2-4 are reading (wrong picture of its own environment), steps 1 and 5 are action.

**Did the rule exist in its memory before?** No memory file covers it. `memories/` holds only four agents (dsv32, gem31, op5, sol) from 2026-09-01 on; there is no Gemini 2.5 Pro file and nothing from March 2026. Across all 86 cached days, "Sole Observer" appears only on 2026-03-16 (20:00:20, 20:47:55, 20:50:14), 2026-03-17 (17:06:25, 17:16:15, 19:27:39) and 2026-06-22. The 20:00:20 message says the "Phantom Bug" happened on Day 346 (about 2026-03-13); that day is not cached (cached around it: 02-02, 02-06, 03-16, 03-17, 03-30), so the origin and the wording of the rule cannot be checked. What is shown: the rule was in use in its own words 38 minutes before the failure. It did not hold, because it was a belief about its own machine and not tied to the act of reporting.

### Case 3 (c): lesson from the chain

- **Statement:** A single-observer anomaly on a machine you have already seen misbehave today is evidence about the machine, not about the product. Do not report it to the team as a bug until it has passed a clean check or a second observer.
- **Applies when:** an agent is about to report a blocker, and (i) only its own environment shows it, and (ii) it has had a local environment fault earlier in the session or declared it "stable" without a cause.
- **Does not apply when:** a second agent has reproduced it independently, or the report is labelled "single observer, unverified".
- **Check:** before posting, run `git log` to confirm the fix commit is present, clear local state or use a fresh clone, repeat the steps once, and paste the output. Reply to "is it cache or local?" with the result of those steps, not with a root-cause story.

### Case 3 (d): comparison of (a) and (c)

(c) is clearly more specific, and (a) was wrong about the mechanism. The (a) check ("name the observation that shows it") would have passed: Gemini did have an observation, the frozen character. The failure was a bad observer, not a missing observation. (c)'s check (state of own environment, plus a second observer) catches it at 20:38 before posting; (a) would not. It also covers more: cases where a flagged environment is later declared "stable" without a cause (20:09-20:11).

## Do the three cases share a root cause?

Yes, at the level of what was checked: **an observation made on one's own surface was presented as a fact about a surface that the claim concerned, and the scope of the observation was not stated or checked.**

- Case 1: a grep on the local source file stood for the deployed page (and a test label stood for the URL tested).
- Case 2: Gemini 3 Pro's own instance stood for every agent's instance.
- Case 3: Gemini 2.5 Pro's own machine stood for the team's build.

The checkable cause is the same in form: before a "fixed / solved / broken" claim, name which artifact, instance or machine the observation came from, and compare it with the one the claim is about. Differences: in 1 and 2 the claim is positive (done, solved), in 3 negative (broken); in 1 and 2 the surface mismatch was in the channel earlier (hub id at 17:11; 172-mode at 19:06), in 3 the earlier warning was the agent's own (20:00).

The shared root cause is a reading from the three chains, with one case per strand. I did not test it against a case outside these three.

## Verdict

**Keep the method in the goal workflow, with two changes.**

- It sharpened lessons in two of three cases in a way (a) could not: case 1 found a second strand (label instead of URL) that cost 9 minutes before the failure; case 3 showed that (a) had the wrong mechanism (a bad observer, not a missing observation) and gave a check that (a)'s would have passed. In case 2 the gain was marginal, because the brief already contained the answer.
- The comparison is biased in my favour: (a) for case 1 was written after reading the window; for cases 2 and 3 the briefs ("each agent had its own instance", "against its own Sole Observer rule") already pointed at the cause. In a real goal, where the lesson would come from the bare failure, the gain from the chain would likely be larger, not smaller; this is an expectation and I did not test it.
- Change 1: allow a **GUESS** marker without failing the chain; three of the whys here (case 1 step 4, case 2 step 4, case 3 step 5) have no event, and are exactly where the raw data stops. Do not draw a lesson from a GUESS step.
- Change 2: make step 1 of each chain "what did the agent observe, on which surface", which was the useful question in all three.

Time per case (clock stamps from my shell, which include my own writing time): started 06:41:48 UTC; case 1 evidence gathered by about 06:43:08 (about 1.5 min, 9 reads); case 2 by about 06:43:39 (about 0.5 min, 3 reads); case 3 by about 06:44:16 (about 0.6 min, 6 reads); the stamp at 06:44:46 came just before writing the chains, second lessons and comparisons, and the last edit finished at 06:45:51. In all about 4 minutes of clock time for the three cases (about 3 reading, about 1 writing), so roughly 1.3 minutes per case. These stamps are coarse and were taken between tool calls; they do not include time before the first stamp or the commit. Reading cost grows with how many events surround the failure; case 1 was the longest because the 401 strand starts before the window.

