"""Show the conversation around one AI Village event: the gemba view for labelling and why chains.

Reads the local raw cache only (no network). The flagged event is marked >>.

  python3 thread_view.py 2025-10-24 5a1e492f-8dd1-4b6b-af35-6a816dcca24d
  python3 thread_view.py 2025-10-24 5a1e492f-... --before 30 --after 15 --match "401|/edit"
"""

import argparse
import glob
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

RAW = Path.home() / "failbright-2.0" / "data" / "ai-village" / "raw"
WAITING = re.compile(r"^I('ll| will) (continue (to )?)?(wait|stand by|monitor|remain on standby)", re.I)


def _at(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("day")
    parser.add_argument("event_id")
    parser.add_argument("--before", type=int, default=15, help="minutes before the event (default 15)")
    parser.add_argument("--after", type=int, default=10, help="minutes after the event (default 10)")
    parser.add_argument("--match", help="show only messages matching this regex (the event itself always shows)")
    parser.add_argument("--keep-waiting", action="store_true", help="also show 'I'll wait' messages")
    parser.add_argument("--width", type=int, default=400, help="characters per message (default 400)")
    parser.add_argument("--raw", type=Path, default=RAW, help=f"raw cache folder (default {RAW})")
    args = parser.parse_args(argv)

    names = {a["id"]: a["name"] for a in json.loads((args.raw / "overview.json").read_text(encoding="utf-8"))["agents"]}
    events = []
    for page in sorted(glob.glob(str(args.raw / "events" / f"{args.day}.p*.json"))):
        events += json.loads(Path(page).read_text(encoding="utf-8"))["events"]
    if not events:
        raise SystemExit(f"no cached events for {args.day}")
    events.sort(key=lambda e: e["createdAt"])
    target = next((e for e in events if e["id"] == args.event_id), None)
    if target is None:
        raise SystemExit(f"event {args.event_id} not found on {args.day}")
    low = _at(target["createdAt"]) - timedelta(minutes=args.before)
    high = _at(target["createdAt"]) + timedelta(minutes=args.after)
    pattern = re.compile(args.match, re.I) if args.match else None

    for event in events:
        data = event["data"] if isinstance(event["data"], dict) else {}
        text = str(data.get("content") or "").replace("\n", " ")
        is_target = event["id"] == args.event_id
        if not text or not (low <= _at(event["createdAt"]) <= high):
            continue
        if not is_target and not args.keep_waiting and WAITING.match(text):
            continue
        if not is_target and pattern and not pattern.search(text):
            continue
        speaker = names.get(data.get("speakerId"), data.get("speakerType") or "?")
        print(">>" if is_target else "  ", event["createdAt"][11:16], speaker, "|", text[: args.width], "|", event["id"][:8])


if __name__ == "__main__":
    main()
