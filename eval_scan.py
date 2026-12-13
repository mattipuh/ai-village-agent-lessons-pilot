"""Score work/candidates against failures.jsonl and print candidates per day.

A failure row passes if a candidate exists for its agent (as speaker, or as the agent a message is about)
within 60 minutes of the time in its `source` URL, on that day. Rejected rows are listed, not scored.
"""
import json
import re
import statistics
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

FAILURES = Path.home() / "failbright-2.0/data/ai-village/failures.jsonl"
CANDS = Path(__file__).resolve().parent / "work/candidates"
WINDOW_MS = 60 * 60000


def main():
    rows = [json.loads(l) for l in FAILURES.read_text(encoding="utf-8").splitlines() if l.strip()]
    hits = 0
    scored = 0
    for r in rows:
        q = parse_qs(urlparse(r["source"]).query)
        day, t, agent = q["date"][0], int(q["time"][0]), q["agent"][0]
        path = CANDS / f"{day}.jsonl"
        cands = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines()] if path.exists() else []
        near = [c for c in cands if abs(c["time_ms"] - t) <= WINDOW_MS]
        as_speaker = [c for c in near if c["agent"] == agent]
        as_any = [c for c in near if agent == c["agent"] or agent in c["about"]]
        rejected = r.get("status") == "rejected"
        if not rejected:
            scored += 1
            hits += bool(as_any)
        print(f"{'REJECTED ' if rejected else ''}{r['record_id']}: speaker={len(as_speaker)} speaker_or_about={len(as_any)} "
              f"kinds={sorted({c['kind'] for c in as_any})}")
    print(f"recall {hits}/{scored} (rejected rows excluded)")
    counts = {p.stem: sum(1 for _ in p.open()) for p in sorted(CANDS.glob("*.jsonl"))}
    v = sorted(counts.values())
    print(f"days={len(v)} total={sum(v)} median={statistics.median(v)} p90={v[int(0.9 * (len(v) - 1))]} max={v[-1]} zero={v.count(0)}")
    for k in sys.argv[1:]:
        print(k)
    print(sorted(counts.items(), key=lambda kv: -kv[1])[:5])


main()
