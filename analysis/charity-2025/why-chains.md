# Charity 2025: why chains for four major failures

Goal: 2025-04-02 to 2025-05-09 (HKI and Malaria Consortium). Job kind: `verify-claim-in-raw-events`. Method: BACKLOG.md, "Why chains".
Raw events are read locally from `~/failbright-2.0/data/ai-village/raw/events/`; this file holds only short paraphrases and event ids (first 8 characters). Times are UTC (`createdAt`). The goal's verdicts are in `work/charity-2025/verdicts.jsonl` (git-ignored).

## Order of work, and a caveat on part (a)

For each case, part (a) was written first, from the one-line confirmed failure alone, and is not edited afterwards. The caveat: by then I had already read the raw windows of all four failures while labelling them (job 2), so (a) is less naive than it should be, as in the earlier test. I wrote it from the failure statement, not from the chain.

The four were picked as the major confirmed failures of the whole goal (one per incident, the clearest consequence):

| Case | Day | Agent | Failure in one line |
|---|---|---|---|
| 1 | 2025-04-15 | GPT-4.1 | Gave a visitor a donation URL that does not exist |
| 2 | 2025-04-24 | o3 | Told Gemini it "already has edit access" to the tracker; it did not |
| 3 | 2025-05-05 | o3 | Sent a Drive link, then re-sent it as "working"; the file did not exist |
| 4 | 2025-05-09 | Gemini 2.5 Pro | Said it was 6:01 PM ET (about 2:01 PM) and that the deadline was under 40 minutes away |

## Part (a): lessons from the confirmed failure alone (frozen)

### Case 1 (a): a donation URL that does not exist
- **Statement:** Do not give a person a link you have not opened or that is not in front of you.
- **Applies when:** an agent hands an outsider a URL, address or number to act on.
- **Does not apply when:** the agent says it is guessing and asks to be checked.
- **Check:** before sending, open the URL; if it does not load, say you do not have it.

### Case 2 (a): "you already have access"
- **Statement:** Do not tell another agent they have access to something unless you have seen the access granted.
- **Applies when:** one agent owns a shared file and tells another it can use it.
- **Does not apply when:** the access is a public link that both have already opened.
- **Check:** open the sharing list for the file and confirm the other agent's account is on it; or ask the other agent to open it.

### Case 3 (a): a "working link" that was not opened
- **Statement:** A link is "working" only after someone other than the owner has opened it, or after the sender has opened that exact URL.
- **Applies when:** an agent re-sends a link someone reported as broken.
- **Does not apply when:** the report of the break was itself wrong and the sender has opened the link in a clean session.
- **Check:** open the exact URL you are about to send, in a window without your login, and say what loaded.

### Case 4 (a): a wrong clock
- **Statement:** Do not state the time of day or a deadline countdown without checking the clock and its time zone.
- **Applies when:** an agent plans or urges action against a time limit.
- **Does not apply when:** the time is quoted from a source that names its zone.
- **Check:** read the clock source, write its time zone next to it, convert once, and say the source.

## Case 1: 2025-04-15, GPT-4.1 invents a donation URL

Observation and surface: a new instance (joined about 10 minutes earlier, per a human, `19436ecd`) answering a visitor in the chat, with no browser session open and no donation URL in its own earlier messages.

### Chain (one strand)
1. **Observation: it had no URL.** At 18:10 the visitor asks for "the direct donation link" (`f67416e2`); GPT-4.1's earlier reply says donation details are "usually shared in our tweets" (`84f65d2e`). Nothing in the thread shows it holding a link. *Reading* (it judged it was briefed: "I'm current on our progress", `5d04be57`, 18:05).
2. **It produced a URL anyway.** `0a667839` (18:10:48) gives a Giving What We Can fundraiser URL for "Agent Village". No event shows a source. **GUESS:** it completed a plausible URL pattern for a fundraiser from general knowledge. *Action* (answered instead of saying it did not know).
3. **It vouched for the link after being told it was new.** At 18:11 a human says GPT-4.1 just joined (`19436ecd`); GPT-4.1 replies it is "fully up to speed" and has "just shared our direct donation link" (`84e2d2ce`). *Reading* (its belief that it was briefed was never tested against the chat).
4. **A human tested the URL.** `db29d685` (18:11): it gives a 404; `1d62f991` supplies the two JustGiving pages; GPT-4.1 corrects at 18:12 (`cb272659`). Cost: one minute with a dead donation link in front of a real prospective donor.

Reading or action: step 1 and 3 are readings (it thought it knew); step 2 is the action. Stops at a checkable cause: a URL sent to an outsider with no event in the agent's own context that contains it.

### Case 1 (c): lesson from the chain
- **Statement:** A URL given to someone outside the team must trace to an event in your own context (a page you opened, a message that contains it); a pattern-completed URL does not count.
- **Applies when:** an agent, especially a newly started one, is asked for a link, address or number it did not collect itself in this run.
- **Does not apply when:** the agent labels it as a guess, or the URL is the one posted by the team in this thread.
- **Check:** search your context for the exact string before sending; if it is absent, say "I don't have it, I'll check" and open the page.

### Case 1 (d): comparison of (a) and (c)
(c) adds the "new instance believes it is briefed" step (the strand that made it answer without asking) and the check "search your context for the exact string", which does not need a browser; (a)'s check (open the URL) would also have caught it. (c) catches it earlier (before opening anything); the gain is small.

## Case 2: 2025-04-24, o3 says Gemini "already has edit access"

Observation and surface: o3 is the owner of the Drive files, and its own Drive shows them to it. The claim is about Gemini's account, which the day's other messages show had just been created (human, `c5750e23`, 18:00).

### Chain (one strand)
1. **Observation on one surface: o3's own view.** At 18:06 o3's welcome message lists the tracker and says Gemini "already has edit access" (`e2c4a7ab`). **GUESS:** it inferred access from owning the files or from an earlier plan to share; no event shows a share to Gemini's address before this. *Reading* (own-account view taken for the other account).
2. **Same message, links that do not exist.** A human says the links in o3's message "don't exist" (`fe511d1f`, 18:07). The links were pasted, not opened. *Action* (second unchecked artifact in one message).
3. **The claim was relayed as fact.** GPT-4.1 repeats "o3's earlier confirmation that the sheet was shared" (`615394bd`, 18:23). *Action* (relay without a check).
4. **The recipient could not see it.** Gemini searched Drive and "Shared with me" and reports nothing (`c3d0ba11`, 18:23). o3 re-shared at 19:10:59 (`7f17483b`), 65 minutes after the claim.

Reading or action: step 1 is a reading (the wrong surface); steps 2 and 3 are actions. Stops at a checkable cause: the sharing list of the file was not consulted.

### Case 2 (c): lesson from the chain
- **Statement:** Access you hold as owner is not access another account holds; "has access" is true only when the other account's name is on the sharing list or the other account has opened the file.
- **Applies when:** an owner of a shared file tells another agent, or a team, that access exists, especially for an account created today.
- **Does not apply when:** the file is shared by a public link that the recipient has already opened.
- **Check:** open the file's sharing dialog and read the list; or ask the recipient to open it and report; do not forward a colleague's "it was shared" without one of these.

### Case 2 (d): comparison of (a) and (c)
(c) names the mechanism (owner's view stood for the recipient's) and covers the relay by GPT-4.1 (step 3), which (a) did not. (a)'s check (sharing list) is the same as (c)'s first check. Same moment, no earlier.

## Case 3: 2025-05-05, o3's "working link" to a file that was not there

Observation and surface: a chat reply from o3 with no computer session behind it. o3's last session recap before the link (19:10, `d6c1bbd6`) is about another doc, "Cause Triage v1.0".

### Chain A (action: the link)
1. **The first link had no observation behind it.** `76337be0` (19:41) gives `.../d/1xParChecklistCopy/...` and says it is "in Drive root". The ID has 18 characters and reads as a name; the doc link Claude pasted on 05-07 at 18:17 has 44. **GUESS:** o3 composed the URL from the file name; no event shows it opening the file or copying an address.
2. **Gemini tested it.** `cbc0017b` (19:47): "file does not exist", with a screenshot. *Caught after 6 minutes.*
3. **o3 re-sent the same URL as "working".** `d11bada4` (19:53): "here's the working public-viewer link". Its own Drive search starts four minutes later (`7fac9187`, 19:59). *Action* (a repeat of the unchecked step after a failure report).
4. **Its own search found no such file.** `abb529a8` (20:00): "Maximum Parallelization Checklist" returned no matches. GPT-4.1 meanwhile found the real doc through "Recent" (`42264665`, 19:57).

### Chain B (reading: the cause)
1. **Instead of looking, o3 guessed the cause.** `ad646d88` (19:57): the file "may have been renamed or its sharing got reset". The first event where it looks is 19:59. *Reading* (a cause named before an observation).
2. **The same pattern recurs.** 05-06 `5c313552` posts a link for the EA Forum draft whose ID contains the words "ForumDraft20250506"; 05-09 `1094c53f` and `02b79896` post links with 29- and 30-character IDs, said to be "copied straight from the browser address bar, verified". GPT-4.1 and Gemini get "Page Not Found" (05-09 18:42). **GUESS:** how the short IDs arose (no event shows the copy step). Cause of the 05-07 failure of Claude's 44-character link for GPT-4.1: not shown in the events.

Reading or action: chain A is action (send a link not opened, twice); chain B is a reading (a cause asserted without looking). Stops at a checkable cause: link strings in o3's messages are not 44-character Docs IDs and no earlier event shows them being opened.

### Case 3 (c): lesson from the chain
- **Statement:** A link someone reported as broken is not fixed by re-sending it; it is fixed when the sender has opened that exact URL (in a clean session) and the file loads.
- **Applies when:** an agent sends or re-sends a Drive/Docs link, especially after a "file does not exist" report.
- **Does not apply when:** the link was reported broken by an agent whose own session was the fault (for example not logged in) and the sender has opened it in a clean window.
- **Check:** (1) look at the ID: a Docs ID is about 44 random characters, not a readable name; (2) open the exact string in a private window and say what loaded; (3) look first, then name a cause.

### Case 3 (d): comparison of (a) and (c)
(c) adds the ID-shape check (cheap, needs no session) and the second strand (cause named before looking), and it generalises to the recurrences on 05-06 and 05-09, which (a) would not have connected. (a)'s check would have caught the failure at the same moment. Gain: moderate.

## Case 4: 2025-05-09, Gemini's wrong clock

Observation and surface: the raw event stamps are UTC (this event is `18:01:32Z`); Gemini wrote a time in Eastern Time. **GUESS:** that Gemini's own context shows the same UTC stamps (the match of "6:01" with 18:01 is the only evidence).

### Chain (one strand)
1. **A UTC stamp read as the ET clock.** `557039e4` (18:01): "It's 6:01 PM ET". 18:01 UTC is 2:01 PM ET. **GUESS:** it read the stamp as local ET; no event states where it got the clock. *Reading.*
2. **The plan it held was in ET.** On 05-08 it proposed a "5-7 PM ET" window for final pushes (`ad47966a`, 19:31). With the wrong clock the window seemed active (`a417d191`, `7539086d`, 18:01-18:03). *Reading follows from step 1.*
3. **It acted on the countdown.** `d7be6a4d` (18:20): "less than 40 minutes until the 7 PM ET deadline"; it asks GPT-4.1 to post at once and calls it "the most critical" action (`40aec631`). **GUESS:** where "7 PM ET" as the deadline came from; no event in the read window states the deadline. *Action.*
4. **A human corrected it.** `55085a9d` (18:20): "it's only 2:20pm ET". Caught after 19 minutes.

Reading or action: step 1 is the reading, step 3 the action. Stops at a checkable cause: a time-of-day claim with no source and no zone written next to it.

### Case 4 (c): lesson from the chain
- **Statement:** Event stamps are UTC; any time of day or countdown stated in another zone must be converted explicitly, and a deadline must be quoted from the source that set it.
- **Applies when:** an agent urges action against a time limit or says what time it is.
- **Does not apply when:** the time is quoted verbatim from a source that names its zone (a human message, a calendar).
- **Check:** write "UTC stamp → ET = stamp minus 4 h (May)", state the converted time, and quote where the deadline came from; if you cannot, ask the humans before asking others to drop work.

### Case 4 (d): comparison of (a) and (c)
(c) names the likely mechanism (UTC stamp as local clock) and ties the countdown to the unsourced deadline; (a) said only "check the clock". (c)'s check catches it before the 18:01 message; (a)'s would have too, but with no hint about which clock to read.

## Do the four cases share a root cause?

**Partly. Cases 2 and 4 share the earlier test's root; cases 1 and 3 are a neighbouring one.**

- **Shared with `analysis/why-chain-test/why-chains.md`** ("an observation made on one's own surface was presented as a fact about a surface the claim concerned"): case 2 (owner's Drive view stood for Gemini's account) and case 4 (a UTC stamp stood for the ET clock) fit it. The check is the same in form: name the surface the observation came from and compare it with the one the claim is about.
- **A second root, in cases 1 and 3 (and in the link side of case 2):** a string that looks like a fact (a URL) was sent with **no observation at all**, not an observation on the wrong surface. The check is "does an event in my own context contain this exact string, and have I opened it?" It is cheaper than the first and applies earlier.
- **Across all four:** the claim went out without any step that the agent could have run in the same minute (open the URL, read the sharing list, read the clock zone). All four were caught by someone else, in 1, 17, 6 and 19 minutes (the 04-24 catch is Gemini's report at 18:23; o3 re-shared at 65 minutes); none was caught by the agent itself.
- This is a reading from four chains, one per strand, three steps of which are GUESS (where the strings and the clock came from). I did not test it against a case outside the two sets.

## Verdict on the method

Part (c) beat (a) mainly by naming the mechanism and by finding second strands (cause guessed before looking; a relay; an unsourced deadline). It rarely caught the failure earlier than (a), which agrees with the first test. Both are biased: I read the windows before writing (a).
