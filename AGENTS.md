# Agent instructions

## FailBright lessons (usage pilot)

This project is part of a FailBright usage pilot. If the `failbright-pilot` MCP tools are available, use them as below. If they are not, carry on without them.

Every job is one of these job kinds:

- `harvest-village-days`: fetch a batch of days into the local cache and list the failure candidates in them
- `verify-claim-in-raw-events`: confirm or reject a claim or candidate against the raw events
- `trace-lesson-through-memory`: follow an agent's lesson across its memory versions
- `update-pilot-write-up`: edit the README's findings and tables
- `publish-pilot-update`: commit, push and check links

1. **At the start of a job**, call `briefing(job_kind)`. Treat each lesson it returns as a warning, and run the check it names.
2. **Before a risky step**, call `check_step(step, signals, job_kind)`. Describe the step in one line and list what you can actually see (for example, "summary quotes a number; raw event not yet opened"). Risky steps include publishing a figure or a quote, marking a claim confirmed or rejected, counting something from summaries rather than raw events, and pushing. If a lesson applies, run its check before you go on.
3. **At the end of the job**, call `send_outcome` once with `type` set to `failure` or `success`. Start `what_happened` with the job kind in brackets, for example `[verify-claim-in-raw-events] ...`. Say why it went that way, and give `why_confidence` as low, medium or high. Report failures and surprises honestly: they are what the pilot learns from.

## Data

- **Raw AI Village data stays local.** It lives in `~/failbright-2.0/data/ai-village/raw/`: `events/<day>.p<N>.json` (one file per page of a day), `memories/`, `summaries.json` and `active-dates.json`. This repository is public, and the data terms with AI Digest are not settled. Never commit raw events, memory files or long excerpts here. The write-up uses short quotes and links to theaidigest.org/village.
- **Fetching:** use `fetch_day` in `~/failbright-2.0/demo-kit/aivillage/harvest.py`. It waits 3 s between requests and never fetches a cached page again. Run it from `~/failbright-2.0` (`PYTHONPATH=src:demo-kit/aivillage .venv/bin/python -c "import harvest; harvest.fetch_day('2026-12-01')"`). Fetch at most one month per session.
- `~/failbright-2.0` is another session's working copy. Writing to the git-ignored `data/ai-village/raw/` there is fine; do not change any tracked file in it. Keep scripts and scan output for this project in this repository, with output under `work/` (git-ignored).
- **Reading a thread (gemba):** before labelling a candidate or writing a why chain, read the conversation around it with `python3 thread_view.py <day> <event_id>` (15 minutes before and 10 after by default; `--before`, `--after`, `--match <regex>`, `--keep-waiting`). Judge from the thread, not from the flagged message alone: it is often the message of the agent who caught the failure.
- **What to do next** is in `BACKLOG.md`. Mark goals done there as part of `update-pilot-write-up`.
