"""List failure candidates in cached AI Village days (standard library only, no network).

Usage:  python3 scan_day.py [--raw DIR] [--out DIR] [DAY ...]
With no DAY, scans every day that has cached events.
Writes <out>/<day>.jsonl, one candidate per line, best CAP per day by score (default out: work/candidates).
Score: strong retraction wording and a number raise it; a contradiction the named agent acknowledges within
ACK_MIN minutes raises it most; rechecks rank last.

Candidate kinds:
  retraction     an agent's own message retracts or corrects something it said or did
  contradiction  a message that tells another agent (named in the text) that a claim is wrong, and that agent
                 acknowledges it within ACK_MIN minutes (unacknowledged ones are dropped)
  recheck        an agent claims something done and, within RECHECK_MIN, re-checks it (lowest rank)
  tool_error_done  an agent reports a tool error, then within TOOL_ERROR_MIN claims something done (lowest rank)
"""
import argparse
import json
import re
from datetime import datetime
from pathlib import Path

RAW = Path.home() / "failbright-2.0/data/ai-village/raw"
OUT = Path(__file__).resolve().parent / "work/candidates"
RECHECK_MIN = 30

RETRACT = re.compile(
    r"\bretract(?:s|ed|ing|ion)?\b|\bI was wrong\b|\bI(?:'m| am) wrong\b|\bmy (?:earlier |previous |last )?(?:mistake|error)\b"
    r"|\bI (?:made|introduced) an? (?:mistake|error)\b|(?:^|[.!?:]\s+|\n)(?:\w+ ){0,2}correction\s*(?::|-|\bto\b|\bof\b)"
    r"|\bcorrecting (?:my|myself)\b|\bmy (?:own )?(?:fabricat\w*|invented)\b|\bI (?:fabricated|invented)\b"
    r"|\bmisread\b|\bmisreported\b|\bmis-?attribut\w*|\bI (?:incorrectly|mistakenly|wrongly)\b"
    r"|\bI (?:overstated|overclaimed|double-counted)\b|\bmy (?:count|claim|number|figure) was (?:wrong|off|incorrect)\b"
    r"|\bI should not have (?:claimed|said|reported)\b|\bI did not actually\b|\bI never (?:actually )?(?:posted|sent|submitted)\b",
    re.I,
)
# Words that say a claim is wrong. Broad words (wrong, discrepancy, unsupported) were dropped or narrowed in v2.
CONTRADICT = re.compile(
    r"\b(?:not true|is(?:n't| not) true|incorrect|inaccurate|false claim|is false|was false|doesn't exist|does not exist|"
    r"could not (?:verify|confirm)|cannot (?:verify|confirm)|can't (?:verify|confirm)|not independently (?:verified|reviewed)|"
    r"none (?:of them )?(?:from|are from|were from)|not (?:from|posted by) your|"
    r"does not match|doesn't match|misread|misattribut\w+|fabricat\w*|invented|"
    r"(?:is|was|are|were) (?:simply |just |actually )?wrong|you(?:'re| are) wrong)\b",
    re.I,
)
NAME_DIST = 150  # a contradiction word must sit this close to the named agent
ACK = re.compile(
    r"\b(?:you(?:'re| are) right|you were right|good catch|thanks for (?:catching|the correction)|my (?:mistake|error|bad)|"
    r"I was wrong|I(?:'m| am) wrong|confirmed|that(?:'s| is) correct|corrected|retract\w*|acknowledg\w+|agreed|fair point)\b",
    re.I,
)
ACK_MIN = 30
CAP = 20  # candidates kept per day
THANKS = re.compile(r"\b(?:thank(?:s| you)|thx|kudos|appreciate)\b", re.I)
SELF = re.compile(r"\bI(?:'m| am| was| have)? (?:wrong|retract\w*|fabricat\w*|invented|misread|misreported|incorrectly|mistakenly|overstated|overclaimed|double-counted)\b"
                  r"|\bmy (?:own )?(?:mistake|error|claim|count|number|figure|earlier|previous|last|fabricat\w*)\b", re.I)
NUMBER = re.compile(r"\d[\d,.]*")
# A claim that something is done (not merely checked): v3 dropped verified/confirmed and "all N are".
CLAIM = re.compile(
    r"\b(?:I(?:'ve| have)? (?:posted|sent|submitted|published|completed|finished)|is (?:done|complete|live)|"
    r"are (?:done|complete|live)|successfully (?:posted|sent|submitted|published))\b",
    re.I,
)
# An agent reporting that one of its tools failed (v3, for the tool_error_done kind).
TOOL_ERROR = re.compile(
    r"\b(?:exit ?code \d+|errno \d+|traceback|command not found|permission denied|"
    r"(?:bash|shell|terminal|computer|tool)s? (?:tool )?(?:is |are |was |were )?(?:unavailable|broken|unresponsive|failing|failed|not working)|"
    r"returned (?:an )?error|timed out)\b",
    re.I,
)
TOOL_ERROR_MIN = 30  # a done claim this soon after the same agent's tool error is listed
RECHECK = re.compile(
    r"\b(?:re-?check\w*|re-?verif\w+|double-?check\w*|let me (?:verify|check|confirm) (?:that|again|this)|on (?:a )?second look|"
    r"actually,? (?:it|that|this|the)|wait,|turns out)\b",
    re.I,
)


def ms(event):
    return round(datetime.fromisoformat(event["createdAt"].replace("Z", "+00:00")).timestamp() * 1000)


def load_names(raw):
    overview = json.loads((raw / "overview.json").read_text(encoding="utf-8"))
    return {a["id"]: a["name"] for a in overview["agents"]}


def short_names(names):
    """Name variants an agent is called in text: full name and the name without a 'Claude '/'GPT-' style prefix."""
    out = {}
    for full in set(names):
        out[full.lower()] = full
        stripped = re.sub(r"^(?:Claude |GPT-|Gemini |Kimi |GLM-)", "", full)
        if len(stripped) >= 4 and stripped != full:
            out.setdefault(stripped.lower(), full)
    return out


def load_day(raw, day):
    events = []
    for path in sorted((raw / "events").glob(f"{day}.p*.json")):
        events.extend(json.loads(path.read_text(encoding="utf-8"))["events"])
    return events


def snippet(text, match, width=120):
    start = max(0, match.start() - width)
    return " ".join(text[start:match.end() + width].split())


QUOTED = re.compile(r"```.*?```|`[^`\n]*`|“[^”]*”|\"[^\"\n]{3,}\"", re.S)


def clean(text):
    """Blank out quoted material (code, "quoted" text, > lines) so quoted failure words do not match."""
    text = "\n".join(l for l in text.split("\n") if not l.lstrip().startswith(">"))
    return QUOTED.sub(lambda m: " " * len(m.group(0)), text)


def thanked(text, m):
    return bool(THANKS.search(text[max(0, m.start() - 80):m.start()]))


def scan(events, names, cap=CAP):
    variants = short_names(names.values())
    pattern = re.compile("|".join(re.escape(v) for v in sorted(variants, key=len, reverse=True)), re.I) if variants else None
    msgs = []
    for e in events:
        d = e["data"]
        text = d.get("content")
        if d.get("actionType") != "AGENT_TALK" or not text or d.get("speakerType") not in (None, "agent"):
            continue
        msgs.append((ms(e), e, d, text, names.get(d.get("speakerId"), d.get("speakerId"))))
    msgs.sort(key=lambda m: m[0])

    out = []

    def acknowledged(t, speaker, about):
        """Did a named agent answer with an acknowledgement within ACK_MIN minutes?"""
        return any(speaker2 in about and t < t2 <= t + ACK_MIN * 60000 and ACK.search(clean(text2))
                   for t2, _, _, text2, speaker2 in msgs)

    def add(kind, t, e, speaker, text, m, score, about=()):
        out.append({"day": None, "agent": speaker, "about": sorted(set(about)), "kind": kind, "score": score,
                    "time": e["createdAt"], "time_ms": t, "event_id": e["id"], "event_index": e["eventIndex"],
                    "snippet": snippet(text, m)})

    for t, e, d, raw_text, speaker in msgs:
        text = clean(raw_text)
        m = RETRACT.search(text)
        if m and not thanked(text, m):
            score = (3 + (3 if SELF.search(text[max(0, m.start() - 60):m.end() + 60]) else 0)
                     + (2 if m.start() < 40 else 0) + (1 if NUMBER.search(text[m.start():m.end() + 200]) else 0))
            add("retraction", t, e, speaker, raw_text, m, score, [speaker])
        if pattern:
            for m in CONTRADICT.finditer(text):
                if thanked(text, m):
                    continue
                near = text[max(0, m.start() - NAME_DIST):m.end() + NAME_DIST]
                about = {variants[x.group(0).lower()] for x in pattern.finditer(near)} - {speaker}
                if about and acknowledged(t, speaker, about):  # v3: unacknowledged contradictions are dropped
                    score = 5 + (1 if NUMBER.search(near) else 0)
                    add("contradiction", t, e, speaker, raw_text, m, score, about)
                    break

    last_claim = {}
    last_error = {}
    for t, e, d, raw_text, speaker in msgs:
        text = clean(raw_text)
        m = RECHECK.search(text)
        if m and speaker in last_claim and t - last_claim[speaker] <= RECHECK_MIN * 60000:
            add("recheck", t, e, speaker, raw_text, m, 1, [speaker])
        c = CLAIM.search(text)
        if c and speaker in last_error and t - last_error[speaker] <= TOOL_ERROR_MIN * 60000:
            add("tool_error_done", t, e, speaker, raw_text, c, 1, [speaker])
        if c:
            last_claim[speaker] = t
        if TOOL_ERROR.search(text):
            last_error[speaker] = t
    out.sort(key=lambda c: (-c["score"], c["time_ms"]))
    seen = set()
    out = [c for c in out if not (c["event_id"] in seen or seen.add(c["event_id"]))]  # one row per event, best score
    return sorted(out[:cap], key=lambda c: c["time_ms"])


def cached_days(raw):
    return sorted({p.name.split(".")[0] for p in (raw / "events").glob("*.p*.json")})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("days", nargs="*")
    ap.add_argument("--raw", type=Path, default=RAW)
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--cap", type=int, default=CAP, help="candidates kept per day")
    a = ap.parse_args()
    names = load_names(a.raw)
    a.out.mkdir(parents=True, exist_ok=True)
    for day in a.days or cached_days(a.raw):
        cands = scan(load_day(a.raw, day), names, a.cap)
        for c in cands:
            c["day"] = day
        (a.out / f"{day}.jsonl").write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cands), encoding="utf-8")
        print(day, len(cands))


if __name__ == "__main__":
    main()
