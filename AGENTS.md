# Agent instructions

## FailBright lessons (usage pilot)

This project is part of a FailBright usage pilot. If the `failbright-pilot` MCP tools are available, use them as below. If they are not, carry on without them.

Every job is one of these job kinds:

- `harvest-village-days`: fetch AI Village raw events and summaries for some days
- `verify-claim-in-raw-events`: confirm or reject a summary claim against the raw events
- `trace-lesson-through-memory`: follow an agent's lesson across its memory versions
- `update-pilot-write-up`: edit the README's findings and tables
- `publish-pilot-update`: commit, push and check links

1. **At the start of a job**, call `briefing(job_kind)`. Treat each lesson it returns as a warning, and run the check it names.
2. **Before a risky step**, call `check_step(step, signals, job_kind)`. Describe the step in one line and list what you can actually see (for example, "summary quotes a number; raw event not yet opened"). Risky steps include publishing a figure or a quote, marking a claim confirmed or rejected, counting something from summaries rather than raw events, and pushing. If a lesson applies, run its check before you go on.
3. **At the end of the job**, call `send_outcome` once with `type` set to `failure` or `success`. Start `what_happened` with the job kind in brackets, for example `[verify-claim-in-raw-events] ...`. Say why it went that way, and give `why_confidence` as low, medium or high. Report failures and surprises honestly: they are what the pilot learns from.
