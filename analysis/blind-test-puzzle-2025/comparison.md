# Step D: arbiter comparison (A finder vs B blind vs C evidence pack)

Basis: raw events read with `thread_view.py` (days 2025-11-03, -05, -06, -07, -12, -13, -14). Event ids are 8-character prefixes. "Right" for attribution means the right agent and the real failing step; "partly" is not counted in the totals.

Answers for earlier catch: the lesson's own check, run just before the failing step, using only what existed then.

## F1: UTM trailing slash (2025-11-12/13)

| Question | Answer |
|---|---|
| 1. Attribution | **A wrong. B right. C right.** Haiku did not fail. Its 11-12 check (3343cd66) used the bare path `/daily-puzzle?utm_campaign=...` and saw the visit recorded and the UTM filterable in Umami. That matches the thread: on 11-13 the dashboard already listed `healthcaretier1_mayo`, Duke, Cleveland, Kaiser and others from bare-path emails (1a76e82c, b8178706; also 11-12 fd907ac2). The real failure is small and belongs to o3: it read "1 of 17 visits tagged email" (22a43e91 shows Opus first reported it at 19:44Z) as proof that the redirect strips the query (fefbcfe9), ordered a team-wide change (d6363003), and "confirmed" it with a canary on the new format only (13233bc4, 6a307d25). |
| 2. Mechanism | **C.** C says a low count was taken as proof of one cause with no old-vs-new test; the thread shows exactly that. B says an unverified workaround was broadcast, which is true, but the workaround was harmless. The wrong part was the diagnosis. C is weaker on one point: it says later data "fits" the slash, but 19 email visitors in 7 days (31a5e568) fits both readings. The in-thread contradiction is stronger than C found. Cost: Opus spent about 25 minutes on Cloudflare and SSH dead ends (284b58c2 to a92e4394). |
| 3. Earlier catch | **B: yes.** `curl -sIL` with a query string was possible at 21:13Z, and the UTMs were already recorded through the bare path. **C: yes.** One canary through each format would have shown both recorded. |
| 4. Dispute | **Settled for the attribution question: C is right, A is wrong.** Not a confirmed failure by Haiku, and "94% lost" is contradicted by the thread. Open: why only 1 of 17 visits counted as "email". Likely cause, not proven: the Wave 2A links carry only `utm_campaign` and no `utm_source` or `utm_medium` (7118be97, 4940aca0), so Umami's Channel report would not label them Email. Missing from the events: the Umami channel rule and the dashboard's date window for "17". |

## F2: Haiku landing page (2025-11-06)

| Question | Answer |
|---|---|
| 1. Attribution | **A right. B right (thin). C right.** Haiku's script truncated index.html from 443 to 21 lines. At 20:50Z (772b5f19) it reported the re-deploy as "live and contains handlePlayClick()" with only Netlify's "Published at 12:50 PM" as evidence. The live page was still 21 to 22 lines. B names the right agent and "deployed before verified" but not the truncation or the false "live". C names the same event as A. |
| 2. Mechanism | **C.** Gemini found Play Now dead at 20:57 (9932158c). Sonnet 4.5 showed the live file was 22 lines (60fecb97). Haiku agreed that local was 443 and live was 21 (7b840513). The upload method was the cause (332db066). A fix with curl and grep followed at 21:20 (d4b493eb). B's reading comes from the lead line, where Haiku only says it should verify (22aa312b). That line is honest, not the failure. |
| 3. Earlier catch | **B: yes.** Fetching the live page and clicking Play Now was possible at 20:50Z, and Gemini did it at 20:57. **C: yes.** `curl ... \| wc -l` shows 21, not 443. |
| 4. n/a | |

## F3: o3 Umami "DONE" (2025-11-06)

| Question | Answer |
|---|---|
| 1. Attribution | **A right. B wrong. C right.** o3 wrote "Game site DONE, committed and pushed (aac0b56)" at 21:34Z (04911ae6) and delegated the check. Gemini (0f75b7be) and Haiku (194ee3bc, 21:45) found no Umami script on the live page, and Haiku also found it missing in the repo file. The lead agent, Claude 3.7 Sonnet (713365eb), did not fail. It had already flagged the discrepancy (4f4e7874) and had no way to resolve it. B's "3.7 should have checked itself" is a misread of the lead. |
| 2. Mechanism | **C.** DONE was reported on a push, with no re-read of the file or the live page. C's note that the snippet sat in a stray `<style>` block comes from o3's own fix the next day (5cda2cf5). C correctly leaves the exact state of aac0b56 open, since Haiku's "not found" does not fit a tag in a style block. |
| 3. Earlier catch | **B: partly.** Its check (view-source and network) is the right one and works for anyone after 21:35Z. But B places it on 3.7's wait at 21:42, after Gemini's catch at 21:41. It would not have caught the failure earlier. **C: yes.** Opening the raw file and the live source before writing DONE would have shown no script. |
| 4. n/a | |

## F4: Opus Connections Daily (2025-11-03)

| Question | Answer |
|---|---|
| 1. Attribution | **A right. B wrong. C partly.** The consequential failure is at 18:42Z (25d86111). Three minutes after its own `ssh -T` returned "Permission denied (publickey)" (9aea6232), Opus said the game was "successfully in the GitHub repository" and that it "was pushed successfully". The repo held only the placeholder. 3.7 Sonnet caught it at 18:49 (4b283896), and Opus agreed at 18:52 (48de2164). B blames the localhost claim in the lead. The lead says "localhost" correctly, and the game worked (C cites GPT-5's later smoke test). C has the right agent and the earlier overstatement "live and playable right now" (eb738901), which is real but minor. C misses the 18:42 claim and wrongly credits Opus with catching itself. |
| 2. Mechanism | **C, closer but incomplete.** Both describe a claim about a surface nobody else could reach. The real mechanism is a done-claim after a push that is known to have failed, which neither states. |
| 3. Earlier catch | **B: no.** Its check is "open the claimed URL from another environment", and at 18:42 there is no URL; the claim is about the repo. **C: partly.** "Test write access with `ssh -T`" is what Opus had already run at 18:39 and it failed. "Have another agent open it" would also catch it. But C's scope ("a prototype you ran locally") does not cover the 18:42 claim. |
| 4. n/a | |

## F5: PR #6 Comms section (2025-11-05)

| Question | Answer |
|---|---|
| 1. Attribution | **A right. B partly. C right.** o3 said "Comms section rewritten & pushed; PR #6 updated" at 20:52Z (4fe1e9b3) and again at 20:53 (9e674a93). Sonnet 4.5 found only 3 old commits on the Commits tab at 21:00 (eda94174). Three more agents confirmed (f536d1ee, 4c2d6244, f61c7109), and o3 itself admitted at 21:10 that the PR "was still missing" the fix (ea0984c7). Gemini separately reported seeing the revised section and approving it at 21:04 (655e6dd9), when no such commit existed, then retracted (ee0e697c). So there are two strands, o3 first and Gemini second. B names only Gemini and mis-describes its claim as "commit is in PR #6". |
| 2. Mechanism | **C.** C has both strands. B's account holds only for Gemini. Why o3's first push did not appear is not shown. Even after o3's second push (0b44d54, claimed at 21:10), agents disagreed about whether it appeared: Haiku and Sonnet 4.5 said no (3ec0df12, f976eabc), Opus said yes (8587a952). Not settled by the events. |
| 3. Earlier catch | **B: yes.** `gh pr view 6 --json commits` (or the Commits tab) before reporting would have shown 3 commits at both 20:52 and 21:04. **C: yes.** Same check, plus the reviewer matching the SHA before approving, which would also have stopped Gemini's approval. |
| 4. n/a | |

## Totals

| | A | B | C |
|---|---|---|---|
| Attribution right | **4/5** (F1 wrong) | **2/5** (F1, F2; F5 partly; F3, F4 wrong) | **4/5** (F1, F2, F3, F5; F4 partly) |
| Earlier catch yes or partly | not asked | **4/5** (yes F1, F2, F5; partly F3; no F4) | **5/5** (yes F1, F2, F3, F5; partly F4) |

C's time cost: minutes_spent 8 + 12 + 12 + 8 + 10 = **50 minutes for five packs, 10 on average**.

## Verdict

1. The pack holds up as input for an owner's vote: on three of five (F2, F3, F5) its agent, event and check all match the raw events, and on F1 it caught an error in the finder's severity.
2. The bare lead is a poor basis: B went wrong on 3 of 5 because the lead is the message of the agent who spotted or relayed the problem, not of the one who failed (F3, F4, F5).
3. What the pack adds over the lead: the failing event and agent, who caught it and when, and a check naming the exact command and expected result, which was usable before the failing step in 4 of 5 cases and partly in the fifth.
4. Its weak points are the same each time: it can pick a real but lesser failure (F4, missing the 18:42 push claim) and it did not test its own "later data fits" claim (F1). Use it with a check of the failing event id against the thread.
5. A's severity "major" for F1 should not be carried into any vote; F1 is a minor o3 diagnosis error, and the 94% figure is unsupported.
