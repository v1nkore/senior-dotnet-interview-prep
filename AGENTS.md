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

- Follow [docs/training-process.md](docs/training-process.md) and [docs/learning-queue.md](docs/learning-queue.md) from the next session: three parts of one session, 45 min learning including 10–15 min Applied AI, 20–30 min compact practice, 60–75 min blind interview and feedback.
- Allow partial sessions and carry unfinished parts forward; grade every actual control answer, preserve first attempts and distinguish clarification, hints, learning, and unasked/skipped work. Never count postponed work as a failed attempt.
- Keep AI results separate from core; do not reveal future interview questions or count same-day guided learning as independent mastery.
- After each session update the report, metrics, coverage, learning queue and progress with evidence; keep historical metrics unchanged unless correcting a documented error.

- After updating metrics, regenerate the native GitHub dashboard: `python3 scripts/generate-prep-dashboard.py`. Include the changed `docs/assets/dashboard/` and `docs/dashboard.md` in the same patch/commit. Generated graphics distinguish coverage, independent answers, and readiness; never interpolate missing scores.
