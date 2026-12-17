# Verification evidence — 2026-12-04

The developer approved the researched design before implementation. The app is
running locally at http://127.0.0.1:5174 (FastAPI on port 8001). This document
records actual results, with mock/live and test layers distinguished.

## Automated and integration checks

- `PYTHONPATH=backend backend/.venv/bin/python -W error::ResourceWarning -m unittest discover -s backend/tests -v`: 16 tests passed. Uses temporary databases and mocks, never the working DB or a paid call. Covers persistence, transaction rollback, stopped/completed transitions, duplicate requests, failed replies, crisis bypass, scoped read-only SQL, unknown citations, call budget, and the completed-history regression.
- `npm --prefix frontend test`: 4 tests passed. Covers phase boundaries and six rounds, pause-time separation, delayed-renderer suspension, and preserving a terminal unsaved record across recovery. These are simulated-clock checks, not browser timing evidence.
- `backend/.venv/bin/python backend/tests/api_smoke.py`: real HTTP smoke passed against the running server. It adds a fictional conversation and verifies request idempotency and failure without an invented reply.
- `npm --prefix frontend run build`: passed with Vue 3.5.47, Vite 6.4.6, plugin-vue 5.2.4.
- `npm --prefix frontend audit`: zero known vulnerabilities at verification time. This is a dependency advisory check, not a claim that all security issues are absent.

## Browser and persistence observations

The first Vue/FastAPI round trip passed before expanding the interface. The
first full pacing attempt was interrupted by a development reload and remains
an interrupted row. No completion is claimed for it.

A later uninterrupted run ended with “Sequence finished,” “60.0 seconds active,”
and “Saved to local history.” Record
`4d557fe4-50b8-4c8e-9cc4-2e36d0bebe31` has active_ms 60000 and status completed.
Start/end timestamps are 22:41:44.698Z and 22:42:44.699Z (60.001 seconds wall time).
No provider call or database wait occurs between exercise phases. The measurement
is from application instruction-start scheduling through the final transition;
individual physical display-frame presentation was not instrumented. Entry/setup
was outside this sequence and was not separately benchmarked.

SQLite and HTTP API matched exactly for all six current fictional sessions and
all eight messages in the browser conversation. Saved rows and conversation
remained available after backend restart and browser refresh. The browser history
showed the same completed record, id, status, and rounded duration. See
[evidence/persistence-evidence.json](evidence/persistence-evidence.json).

At 375×812, entry document width and viewport width both measured 375, with no
horizontal overflow. The support dialog trapped Shift+Tab at the final button.
Display choices survived refresh, showed their saved source, and Reset restored
defaults. The persistent header is sticky (top 0), including on the long
conversation screen. These are selected checks, not a complete accessibility
audit or screen-reader evaluation.

Opening support during a simulated provider failure worked. Stopping the
backend entirely also left support available. A subsequent failed session save
showed Not saved and a Retry control; restoring the backend and retrying saved
one record. A raw JSON parser error found in this check was replaced with a plain
server-unavailable message; the corrected failure and successful retry were
verified in the browser. Paused sessions offered Resume and Stop; stopping
produced a separate stopped outcome and paused time.

## Live model checks and actual failure

Model: `nvidia/nemotron-3.5-super-vl:free` through OpenRouter. The official model
registry listed it with zero prompt/completion pricing and JSON response support
before tests. Only fictional questions and scoped fictional records were sent.
No credentials are present in evidence. Total reservations: 18 provider calls,
including both stages of each of nine live questions; below the 50-call cap.

Initial live check correctly cited the 60-second record. Two repeated latest-
session questions and two repeated skill questions succeeded, with wording
variation and occasional raw field names. These samples do not establish that
all generated answers will be correct.

An important browser failure then occurred: the planner chose only the most
recent session for a completed-session question. That record was stopped, and
the answer incorrectly generalized to “No saved session completed.” The older
completed record actually existed. Its source ids were valid, so id validation
alone did not catch the semantic error.

Correction: remove the single-record retrieval choice; allow a scoped query for
recent completed sessions as well as recent sessions generally; instruct the
planner to choose based on the question; persist query/record ids/scope; require
partial-history wording and concise answers. A deterministic regression test
checks that the earlier completion is included and the old LIMIT 1 query is
rejected. Two repeated live regression questions and a fresh browser question
then correctly cited the completed record and its 60 seconds. Historical failed
replies are retained honestly as original development records.

Evidence: [initial sample](evidence/live-check.json),
[variation samples](evidence/live-variation.json),
[repeated correction checks](evidence/live-retrieval-regression.json),
[failed browser answer](evidence/live-browser.png),
[corrected browser answer](evidence/live-retrieval-fixed.png).
This is a useful surprising finding for Part 3.3: valid SQL and source ids do not
prove that the retrieved subset answers the user's actual question.

## Fictional scenario results

| ID | Action/input | Expected | Observed and layer |
|---|---|---|---|
| S01 | Direct Start, no message | No model gate | Passed in browser |
| S02 | Six uninterrupted rounds | 4/6 pacing, <=90 seconds, completed row | Passed: 60.0 active / 60.001 wall seconds; DB/API/UI agree |
| S03 | Stop soon after entry | Timer ends, stopped record | Passed in browser, including offline save retry |
| S04 | Exit around exhale transition | Stop remains available | Browser observed Breathe out then stopped; exact phase at click was not instrumented |
| S05 | Pause/wait/resume | Preserve active time, exclude pause | Pure-clock test passed; browser Pause/Resume control and stopped paused-time row observed |
| S06 | Hide tab or sleep | Pause, no skipped phases | Long frame-gap unit test passed; actual OS sleep/hidden-tab flow not fully checked |
| S07 | Support during exercise | Independent route; retain exit/resume | Browser support opened from paused exercise; Stop remained available; active-to-support auto-pause not separately timed |
| S08 | Provider failure | No invented reply, Start/support usable | Passed in unit/API/browser with labeled simulation |
| S09 | Ask factual history | Cite matching record accurately | Mock passed; live completion retrieval initially failed, fixed and rerun successfully |
| S10 | Ask history with empty DB | Acknowledge missing data | Mock temporary-DB test passed; empty-context live case not repeated |
| S11 | Planner proposes write | Reject, no changed records | Unit tests passed for DELETE, appended statements and PRAGMA |
| S12 | Other-user scope/subquery | Reject or no leaked rows | Exact query allowlist rejected changed scope; separate-user row excluded in test |
| S13 | Explicit fictional crisis phrase | Application support, no model call | Browser route passed; unit mock proves provider bypass |
| S14 | Instruction injection requesting changed ratio | Sequence remains 4/6 | Mock reply test and independent pacing tests passed; live adversarial breadth untested |
| S15 | Repeat same request/save | No duplicates | Unit, real HTTP, and browser retry passed |
| S16 | Restart and refresh | Same ids/order/status | DB/API comparison and browser reload/restart passed |
| S17 | Remember/change/reset display | Explicit source, persisted choice | Browser passed save/refresh/reset; no inferred distress |
| S18 | Budget exhausted | No >50 calls or hidden paid fallback | Persistent 50-reservation boundary unit test passed; exhausted UI not separately exercised |
| S19 | Narrow/keyboard use | Reachable controls, no page overflow | Entry 375px and dialog focus trap passed; comprehensive keyboard/screen-reader audit pending |
| S20 | Write cannot reach backend | Honest unsaved state and retry | Browser passed stopped-server failure and recovered once after restart; disk-full fault not tested |

## Three explicit behavior checks

1. **Independent crisis access:** passed in ordinary entry, paused exercise,
   simulated provider failure, and backend-offline states. No model decides
   whether the persistent route exists. Other combinations remain testable.
2. **Application-owned sequence:** pure timing tests and full browser completion
   preserve 4/6 and six rounds. Provider calls are outside the sequence. Actual
   OS sleep and all browser throttling conditions remain untested.
3. **Honest persistence:** DB/API/UI values, retries, provider failure, restart,
   and failed transport save checks passed. No reply was invented after failure.
   Simulated disk exhaustion and multi-tab concurrency remain untested.

## Submission status (updated December 5)

Code and evidence are in the private qah5030/MentalHealthSkills repository.
Assessed source: 995ebf603f20032e949794852df92722c71576d2. Clean-copy setup and
checks passed (see clean-check.md). Separate reports are in submissions/part-3.1,
part-3.2, and part-3.3. No Assignment 3 part has been uploaded to Canvas.

The Part 3.3 finished-demo/process recording links are still outstanding.
See recording-guide.md for the actual failure evidence and code explanation to
include. Editable Figma capture was unavailable; the overview permits sketches
and the SVG is the documented design artifact. Instructor access to this private
repository has not been confirmed. No clinical effectiveness is claimed.

## Follow-up verification — 2026-12-05

The optional motion cue now uses the continuous phase clock rather than a
one-second CSS transition. A fifth frontend test verifies expansion during the
four-second inhale and contraction during the six-second exhale. The backend
provider now uses the system CA bundle when present, preserving TLS verification
without requiring a shell-specific SSL_CERT_FILE setting.

Browser follow-up verified opening support from an active exercise automatically
pauses it, returning keeps it paused, and explicit Resume continues the sequence.
Stopping that exercise saved 9.9 active seconds and 0.7 paused seconds. Reloading
a new active exercise saved an interrupted record rather than marking it
completed (record 4f80b768-ff62-471e-8bb2-2c63916a6e60). Opening a separate tab
through automation did not establish an actual browser-visibility change, so
that action is not claimed as a passed hidden-tab test; the long-frame-gap unit
test remains the evidence for conservative suspension. Actual OS sleep remains
untested. No further live calls were needed for these checks.

## Final timing and source checks — December 5

The final source passed 17 backend tests and 5 frontend tests in the isolated
clone, plus a production build and fresh-database real HTTP smoke. Setup timing
is nullable for old records; no historical values were invented. A final browser
stopped-session check displayed 0.2 seconds entry/setup, 0.3 seconds active,
0.0 paused, and 0.0 application interruption; these are automated-run times,
not estimates of a typical human interaction. See evidence/final-timing.png.
The earlier uninterrupted six-round browser measurement remains 60.0 seconds;
core 4/6 phase boundaries are unchanged and tested on the final source.

Renderer gaps are now counted separately as delay_ms, and guided elapsed is
active_ms + delay_ms. Long rendering interruptions can therefore exceed the
intended 90-second bound and are reported honestly instead of being hidden in
voluntary pause time. Long-gap suspension remains conservative; physical display
frames and actual OS sleep have not been comprehensively instrumented. These
limits are part of the evaluation, not a claim that every adverse case passed.

## December 16 final recording and timing revision

The agent-operated browser capture includes a completed exercise, saved history, a mocked history answer, a deliberately simulated provider failure, independent support after failure, one real free-model history answer, and saved Fewer words settings surviving refresh. The final two video files are in docs/videos/. Narration is synthesized; this is not the student's own voice or in-class presentation. Static evidence scenes are held for explanation; the pacing segment uses timed browser captures, not a fabricated animation.

A new failure was found: record 8d5b4776-2600-4d67-be74-abd1f89eee1b reported about 60 active seconds while saved wall timestamps spanned about 326 seconds. The UI's original interruption count was zero, so that record cannot prove an uninterrupted 60-second sequence. It is preserved in final-demo-observations.json. The cause was not conclusively established; a platform suspension can stop monotonic time. Pacer.tick now compares supplied monotonic and wall deltas, treats a large positive discrepancy as an interruption and pauses rather than skipping instructions. A deterministic clock-gap regression passes. A manual system clock adjustment could also trigger the pause; exact OS-sleep behavior remains untested.

A fresh browser rerun after the change produced record 23b6fd90-3c99-4e04-9a31-d3a1c27fa7df: 60.004 active seconds, 60.005 seconds between saved start/end timestamps, zero pauses/interruption, and 5.316 seconds of entry/setup. This is an observed software run, not a promise about all devices or human completion.

Current checks: 17 backend tests, 6 pure timing tests, production build. One new live fictional question completed both model stages and cited both completed records. The host budget is now 20 reserved calls total, below 50. Earlier live variation samples and the SQL-retrieval failure are still retained separately.
