# Assignment 3.3 — Integration, Evaluation, and Demonstration

Repository: [qah5030/MentalHealthSkills](https://github.com/qah5030/MentalHealthSkills), public for grader access.

Assessed source/evidence commit: [1171b6cba4408a8fee52f9217ea82f0d7679cceb](https://github.com/qah5030/MentalHealthSkills/commit/1171b6cba4408a8fee52f9217ea82f0d7679cceb).

Finished-application demonstration: [2:58 application walkthrough](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/docs/videos/part-3.3-application-demo.mp4).

Process screencast: [1:35 failure, evidence, revision and code explanation](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/docs/videos/part-3.3-process-screencast.mp4).

These recordings were operated and assembled by the Codex agent with synthesized narration. The exercise segment uses timed captures from the real running application; static evidence scenes are held for explanation. They are not the student's own voice or a claim that the live class presentation occurred. Mock/failure modes and live provider results are identified separately.

## Integrated application and design changes

Vue presents six four-second-in/six-second-out rounds. FastAPI owns bounded model calls and persistent operations; SQLite stores messages, request status, sessions, and explicitly selected preferences. Model requests happen outside the exercise sequence and cannot change pacing, Stop, or independent support. The design uses R1 for the short sequence, R2/D4 for visible support, R3/R4 for exit and choice, D1/D2/D3/D6 for fewer demands, and D5 for an optional saved-setting shortcut. Fewer words persists when explicitly remembered; Change/Reset preserve user control. No mood or diagnosis is inferred from activity history.

Implementation/testing moved optional choices out of the entry path, made retrieval scope visible, separated setup, active, pause and interruption measurements, and retained failed requests honestly. This is a local coursework prototype using fictional scenarios, with no therapy, monitoring, or clinical effectiveness claim.

## Evaluation and actual findings

[Verification](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/docs/verification.md) contains twenty fictional scenarios with expected and observed results and three explicit checks: independent support after failure, application-owned sequence/timing, and honest persistence. Routine checks use mocks and temporary databases. Current verification passed 17 backend tests, six pure timing tests, and the production build. Earlier clean-checkout installation and fresh-database HTTP/browser evidence remain in [clean-check.md](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/docs/clean-check.md); the new change alters no dependencies or setup commands.

The earlier live retrieval failure is preserved: a valid source id pointed to the latest stopped row, causing the model to falsely generalize that no session had completed. An older completion contradicted that answer. The correction added a completed-session query, removed the single-row alternative, recorded source scope, and constrained limited-history wording. Repeated live samples and a deterministic regression then retrieved the older completed record. Valid SQL/citations alone do not establish semantic correctness.

The final recording exposed a second timing discrepancy. One record reported 60 active seconds while saved wall timestamps spanned about 326 seconds and recorded no interruption. That record is preserved as a failure, not evidence that the duration requirement passed. The cause was not conclusively established; platform suspension can stop monotonic time. The revision compares wall and monotonic deltas, pauses on a large gap, and records interruption rather than skipping instructions. A new deterministic regression passes. A fresh browser run after the change completed in 60.005 wall seconds, with about 60.004 active seconds, no pause/interruption, and 5.316 seconds of setup reported separately. See [actual observations](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/docs/evidence/final-demo-observations.json) and [corrected timing](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/docs/evidence/final-09-corrected-timing.png).

One additional live fictional history question completed the two-stage OpenRouter workflow and cited both completed records. The host budget now totals20 reserved calls, below50. Historical live variation tests remain separate from deterministic mocks. Current UI checks also showed a failed provider request with no invented assistant reply, support available after failure, and saved display preferences after refresh.

## Generated code and limits

The process recording explains [pacing.js](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/frontend/src/pacing.js): elapsed time modulo10seconds determines the4/6phases, with six rounds; the model does not set the clock. Long renderer gaps and wall/monotonic discrepancies pause the sequence. The [provider](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/backend/app/provider.py) accepts only canonical scoped SELECT queries, binds the fictional user identifier, uses SQLite read-only access/authorization, and bounds execution/rows/context. Writes are separate application operations.

A small live sample cannot establish that every model answer is grounded. Full operating-system sleep behavior, deliberate system clock adjustments, comprehensive screen-reader use, and multi-tab concurrency remain untested. A wall-clock adjustment may trigger a conservative pause. No real distressed person or clinical outcome was tested. Personal in-class presentation and Canvas submission are not claimed.

[Design/rationale](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/docs/design-pipeline.md) · [research reference](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/docs/app-research.md) · [AI-use disclosure](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/AI-USE.md).
