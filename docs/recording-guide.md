# Assignment 3.3 recording guide

Status: final agent-operated application/demo and process walkthrough videos are in docs/videos, with synthesized narration. The separate personal in-class presentation is not claimed. Use fictional
scenarios only. Keep backend/.env, terminals that could print credentials, and
unrelated browser tabs out of the capture. The app stays on localhost; a private
course recording is evidence, not a deployed support service.

The assignment permits one recording with clear sections or two recordings.
A practical target is about 5–7 minutes total; this is a suggested duration,
not a course rule. Use your own words and explain what you understand. The code
and preparation are AI-assisted, as disclosed in AI-USE.md. Do not say you
manually performed agent-operated checks.

## Section A — finished application (about 3 minutes)

1. Show the coursework label and explain: “I chose six rounds of four seconds
   in and six seconds out. This is a fictional coursework prototype.”
2. Point out Start, optional display settings, and persistent Crisis support.
   Start without typing. Let a full sequence run so the reviewer can see its
   pace. At the finish show Timing details: setup is separate from active time.
3. Repeat briefly, Pause, open Crisis support, return, and Stop. Explain there
   is no penalty, score, or inferred emotional state. Do not place a real call
   or send a real text during the demonstration.
4. View local history. Point out completed versus stopped rows, durations, and
   ids. Refresh and show they remain. Show conversation records with times,
   source ids, mode and saved request status. Use a fictional question.
5. In Mock mode ask “Did I finish my last session?” Then demonstrate Simulated
   provider failure; show that the failure adds no assistant reply and Crisis
   support still opens. Identify the simulation honestly.
6. Optionally demonstrate one Live question about completed sessions. It uses
   two provider calls, so use the existing saved live evidence instead if the
   free provider is unavailable. Never call a mock answer live.

## Section B — actual development failure and decision (about 2 minutes)

This is a documented failure, not one you need to recreate or pretend to have
caused yourself. Open these repository evidence files in order:

- docs/evidence/live-browser.png: the original answer incorrectly said no
  session completed because the planner selected only the newest stopped row.
- docs/evidence/completed.png and session-evidence.json: an older completed
  60-second session existed, contradicting that answer.
- backend/app/provider.py: show the two permitted query shapes, especially
  COMPLETED_QUERY. Explain how the question determines the intended retrieval.
- docs/evidence/live-retrieval-regression.json and live-retrieval-fixed.png:
  repeat checks retrieved/cited the earlier completion correctly.

Explain: valid SQL and a real source id did not prove that the selected subset
answered the question. The change removed the single-row option, added completed-
session retrieval, made limited scope explicit, and retained query/record trace.
The remaining limitation is that a small live sample does not prove all future
model replies are grounded; records are still limited to recent scoped rows.

## Section C — explain generated code (about 1 minute)

Open frontend/src/pacing.js:

- cueAt uses elapsed time modulo 10 seconds: the first 4 seconds are inhale,
  the next 6 exhale, for six rounds. At 60 seconds the sequence is finished.
- Pacer.tick uses a monotonic time difference, separates pauses, and suspends
  after a long rendering gap instead of skipping unseen instructions.
- ringScaleAt derives the optional ring from the same clock. It does not use
  model output to set the pace.

Then point out provider.retrieve: exact allowed SQL, bound fictional user id,
read-only connection, SQLite authorizer, deadline and row/context bounds. A
SELECT prefix check alone would not be sufficient. The model cannot directly
write SQLite or change exit/support controls.

## Before adding the link to report.md

Watch the exported video. Check readable text, audible explanation, full-cycle
pacing, and no exposed credentials. Upload to your school-supported video host,
set access so the instructor can play it, and verify playback from the shared
link. Add the finished demo/process link(s) to submissions/part-3.3/report.md.
Do not leave the recording status as pending after adding a real link. Provide
the link here so it can be checked and the report updated before submission.
