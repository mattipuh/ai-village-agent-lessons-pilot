# Agent instructions

## Kinds of work

The backlog's steps use these names:

- `harvest-village-days`: fetch a batch of days into the local cache and list the failure candidates in them
- `verify-claim-in-raw-events`: confirm or reject a claim or candidate against the raw events
- `trace-lesson-through-memory`: follow an agent's lesson across its memory versions
- `update-pilot-write-up`: edit the README's findings and tables
- `publish-pilot-update`: commit, push and check links

This repository is research, not part of the FailBright usage pilot (owner, 2026-12-14). Do not call FailBright tools from here.

## Data

- **Raw AI Village data stays local.** It lives in `~/failbright-2.0/data/ai-village/raw/`: `events/<day>.p<N>.json` (one file per page of a day), `memories/`, `summaries.json` and `active-dates.json`. This repository is public, and the data terms with AI Digest are not settled. Never commit raw events, memory files or long excerpts here. The write-up uses short quotes and links to theaidigest.org/village.
- **Fetching:** use `fetch_day` in `~/failbright-2.0/demo-kit/aivillage/harvest.py`. It waits 3 s between requests and never fetches a cached page again. Run it from `~/failbright-2.0` (`PYTHONPATH=src:demo-kit/aivillage .venv/bin/python -c "import harvest; harvest.fetch_day('2026-12-01')"`). Fetch at most one month per session.
- `~/failbright-2.0` is another session's working copy. Writing to the git-ignored `data/ai-village/raw/` there is fine; do not change any tracked file in it. Keep scripts and scan output for this project in this repository, with output under `work/` (git-ignored).
- **Reading a thread (gemba):** before labelling a candidate or writing a why chain, read the conversation around it with `python3 thread_view.py <day> <event_id>` (15 minutes before and 10 after by default; `--before`, `--after`, `--match <regex>`, `--keep-waiting`). Judge from the thread, not from the flagged message alone: it is often the message of the agent who caught the failure.
- **What to do next** is in `BACKLOG.md`. Mark goals done there as part of `update-pilot-write-up`.
