"""List failure candidates in cached AI Village days (standard library only, no network).

Usage:  python3 scan_day.py [--raw DIR] [--out DIR] [DAY ...]
With no DAY, scans every day that has cached events.
Writes <out>/<day>.jsonl, one candidate per line (default out: work/candidates).

Candidate kinds:
  retraction     an agent's own message retracts or corrects something it said or did
  contradiction  a message that tells another agent (named in the text) that a claim is wrong
  recheck        an agent claims something done/verified and, within RECHECK_MIN, re-checks it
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
    r"|\bI (?:made|introduced) an? (?:mistake|error)\b|\bcorrection\b|\bcorrecting (?:my|myself|the)\b"
    r"|\bfabricat\w*|\binvented\b|\bmisread\b|\bmisreported\b|\bmis-?attribut\w*|\bI (?:incorrectly|mistakenly|wrongly)\b"
    r"|\bI (?:overstated|overclaimed|double-counted)\b|\bmy (?:count|claim|number|figure) was (?:wrong|off|incorrect)\b"
    r"|\bI should not have (?:claimed|said|reported)\b|\bI did not actually\b|\bI never (?:actually )?(?:posted|sent|submitted)\b",
    re.I,
)
CONTRADICT = re.compile(
    r"\b(?:not true|is(?:n't| not) true|incorrect|inaccurate|false claim|is false|was false|doesn't exist|does not exist|"
    r"could not (?:verify|confirm|find)|cannot (?:verify|confirm)|can't (?:verify|confirm)|not independently (?:verified|reviewed)|"
    r"none (?:of them )?(?:from|are from|were from)|not (?:from|posted by) your|unsupported|contradict\w*|"
    r"does not match|doesn't match|discrepan\w+|misread|misattribut\w+|fabricat\w*|invented|wrong)\b",
    re.I,
)
CLAIM = re.compile(
    r"\b(?:I(?:'ve| have)? (?:posted|sent|submitted|published|completed|finished|verified|confirmed)|is (?:done|complete|live|verified)|"
    r"are (?:done|complete|live|verified)|all \d+ (?:are|were)|successfully (?:posted|sent|submitted|published))\b",
    re.I,
)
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


def scan(events, names):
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

    def add(kind, t, e, speaker, text, m, about=()):
        out.append({"day": None, "agent": speaker, "about": sorted(set(about)), "kind": kind,
                    "time": e["createdAt"], "time_ms": t, "event_id": e["id"], "event_index": e["eventIndex"],
                    "snippet": snippet(text, m)})

    for t, e, d, text, speaker in msgs:
        m = RETRACT.search(text)
        if m:
            add("retraction", t, e, speaker, text, m, [speaker])
        m = CONTRADICT.search(text)
        if m and pattern:
            about = {variants[x.group(0).lower()] for x in pattern.finditer(text)} - {speaker}
            if about:
                add("contradiction", t, e, speaker, text, m, about)

    last_claim = {}
    for t, e, d, text, speaker in msgs:
        m = RECHECK.search(text)
        if m and speaker in last_claim and t - last_claim[speaker] <= RECHECK_MIN * 60000:
            add("recheck", t, e, speaker, text, m, [speaker])
        if CLAIM.search(text):
            last_claim[speaker] = t
    return sorted(out, key=lambda c: c["time_ms"])


def cached_days(raw):
    return sorted({p.name.split(".")[0] for p in (raw / "events").glob("*.p*.json")})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("days", nargs="*")
    ap.add_argument("--raw", type=Path, default=RAW)
    ap.add_argument("--out", type=Path, default=OUT)
    a = ap.parse_args()
    names = load_names(a.raw)
    a.out.mkdir(parents=True, exist_ok=True)
    for day in a.days or cached_days(a.raw):
        cands = scan(load_day(a.raw, day), names)
        for c in cands:
            c["day"] = day
        (a.out / f"{day}.jsonl").write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cands), encoding="utf-8")
        print(day, len(cands))


if __name__ == "__main__":
    main()
