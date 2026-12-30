# Interview collaboration rules

- Answer direct technical questions briefly and directly. Lead with the exact answer; expand only when requested or required for correctness.
- Never preface an answer with process narration such as “сейчас проверю”, “дай подумаю”, or “сейчас разложу”.
- Do not end a complete answer with checks such as “подходит?” or “понятно?”, and do not offer optional extra detail unless asked.
- Do not introduce checking questions, optional branches, or a new interview question while the current topic is being clarified.
- Code may be displayed in several complete fragments at once.
- Do not narrate all displayed fragments at once. Wait until the user selects a fragment, explain only that fragment step by step, and move on only when asked.
- Keep interview feedback and the next question visibly separate.
- Announce a topic switch explicitly before the first question in the new topic, especially between Clean Architecture and DDD.
- Do not ask the user to restate an answer that was already given correctly. Move on when they say to continue.

## Current preparation workflow

- Follow [docs/training-process.md](docs/training-process.md) and [docs/learning-queue.md](docs/learning-queue.md): three parts of one session, 35–45 min learning including 10–15 min Applied AI, 40–50 min overall practice (one compact task 20–30 min plus independent test/run or experiment), 55–65 min blind interview and feedback, adapt to time and energy.
- Keep only three active P0 outcome tracks from the queue: SQL on PostgreSQL, concurrent integration test, independent system design. Rotate the remaining topics and review the 5–7-session [cycle targets](docs/month-plan.md#контрольный-цикл-после-30-декабря); do not mark a target complete without evidence. Study 2–3 weak mechanisms and AI each full session; include STAR and audit breadth/transfer every three full sessions. Run a blind mixed mock every 3–5 full sessions, withholding solutions until submission.
- Capture first submissions, self-authored vs provided tests, actual runtime/database/output and elapsed time when available. Run safe local experiments, distinguish simulation from actual integration; no new practice result or score for a plan change.
- Allow partial sessions and carry unfinished parts forward; grade every actual control answer, preserve first attempts and distinguish clarification, hints, learning, and unasked/skipped work. Never count postponed work as a failed attempt.
- Keep AI results separate from core; do not reveal future interview questions or count same-day guided learning as independent mastery.
- After each session update the report, metrics, coverage, learning queue and progress with evidence; keep historical metrics unchanged unless correcting a documented error.

- After updating metrics, regenerate the native GitHub dashboard: `python3 scripts/generate-prep-dashboard.py`. Include the changed `docs/assets/dashboard/` and `docs/dashboard.md` in the same patch/commit. Generated graphics distinguish coverage, independent answers, and readiness; never interpolate missing scores.
