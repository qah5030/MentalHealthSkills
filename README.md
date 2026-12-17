# Mental Health Skills App

IST 402 — Assignment 3 · Research, implementation, and evaluation

Repository: https://github.com/qah5030/MentalHealthSkills (public for grading).

## Purpose

Build a local application that lets someone practice a short skill, stop at any
point, and return to useful session history. The interface should ask for little
reading or typing and keep the person in control. A conversational model can
help introduce the skill and explain the app, using reviewed content and saved
context.

This is a coursework prototype, tested only with fictional scenarios. It must
not diagnose, provide therapy, imply human monitoring, or be offered as a real
mental health support service.

## Current scope

The developer approved the researched design on 2026-12-04. A local working
prototype now includes application-owned pacing, pause/stop, independent US
crisis information, SQLite sessions/messages, saved display preferences,
conversation/history views, deterministic mock replies, a failure simulation,
and a bounded OpenRouter adapter. Live mode is configured locally and has passed a small fictional-data check;
repeatable tests still default to mock mode.
The final application and process recordings are in docs/videos; see docs/verification.md for exactly what was checked and its limits.

## Approved design guidelines

- **Skill:** six 10-second cycles: inhale 4 seconds, exhale 6 seconds, totaling
  60 seconds from the first inhale instruction to the final exhale ending.
  Fictional task: Alex wants to try the pacing cue between study tasks, without
  describing a mood or writing about personal experiences.
- **Flow:** entry → optional explanation or direct start → breathing → neutral
  finish → optional history. Pause, Stop, and Crisis support stay available.
  Stopping has no penalty, score, streak, or mandatory explanation.
- **Interface:** one instruction at a time, neutral colors, large countdown,
  visible focus, no audio requirement. Numeric/static cues are the default;
  optional gentle motion can be turned off. Display options are in a secondary
  disclosure so first-time entry stays simple. A manual “Fewer words” control
  contracts explanatory text without hiding Stop or Crisis support.
- **Rationale:** R1 supports the short duration; R2/D4 support persistent crisis
  access; R3/R4 support exit and explicit choice; D1/D2/D3/D6 support concise,
  low-demand screens. D5 supports an optional “Use last settings” shortcut.
- **Model:** optional questions about the reviewed skill and factual saved
  session history, with checked SQL retrieval and record citations. The model
  cannot set timing, change steps, interpret emotional state, or provide therapy.
  Model requests occur outside the timed exercise and cannot prevent starting it.
- **Personalization:** save explicitly selected display preferences only when
  requested. Explain the source of a suggestion and offer a visible reset/change
  control. Session duration is activity data, never evidence of improvement.
- **Alternatives:** chat-first entry adds reading and delay; automatic distress
  inference removes user control; a continuously expanding circle can be visually
  demanding. Prefer direct start, user-selected contraction, and static cues.

Detailed rationale, alternatives, contracts, and open questions live in
`docs/design-pipeline.md`. These are design choices, not observations
from testing or an assertion of clinical effectiveness.

## Technology and separation

- Frontend: Vue with JavaScript, HTML, and CSS. It presents the interface,
  responds to input, and sends HTTP requests to the backend. Node.js provides
  the frontend development tools.
- Backend: Python with FastAPI. It exposes the API, validates requests, applies
  business rules, calls the conversational model, and reads/writes the database.
- Database: SQLite. The planned database is data/app.sqlite3. Only the Python
  backend accesses it; the frontend receives data through the API.

The application runs on localhost.

## Secrets and APIs

Store model-provider API keys and other secrets in `backend/.env`. Keep this
file out of Git with `.gitignore` before adding credentials. Provide a
`backend/.env.example` containing variable names and empty or dummy values so
another developer knows what to configure. The backend must explicitly load its
configuration; placing a file in the folder does not load it automatically.
Never put private keys in Vue code, browser-exposed environment variables,
API responses, logs, screenshots, prompts, or Figma.

Vue calls our FastAPI endpoints using HTTP and JSON. FastAPI validates requests,
calls the external model API, and reads or writes SQLite. Document each endpoint's
input, response, and failure behavior in `docs/design-pipeline.md`. Use finite
timeouts, clear loading and failure states, and a bounded number of provider
calls. A configured key, a mocked response, and a successful live API call are
different checks. Ordinary history browsing should not require a model call.

## Conversations, RAG, and data views

Save submitted user messages and actual model replies in SQLite, linked by a
conversation ID. Keep a message ID, role, content, timestamp, and request status
so the app can reconstruct the conversation in order. Store exercise outcomes
and preferences in related records. A failed model request must not create a
fabricated reply, and a failed database write must not appear as a successful
save. Saved records should survive refresh and backend restart without duplicates.

**Retrieval-augmented generation (RAG)** supplies relevant stored information to
the model before it answers. Use the SQL-based pattern covered in class:

1. FastAPI sends the question and relevant database schema to the model API.
2. The model proposes a retrieval query. FastAPI checks it, restricts it to
   allowed data for the current conversation or demo user, and executes it using
   read-only SQLite access with limits on the results.
3. FastAPI sends the selected records and reviewed skill information in a second
   model call. The answer should identify its supporting records and acknowledge
   missing information instead of inventing history.
4. Backend application code saves the actual reply and returns the result to Vue.

The model never connects directly to SQLite. RAG retrieval cannot insert,
update, or delete records; normal conversation saves use separate, parameterized
backend operations. The query-planning and answer-generation calls both count
toward the API budget. SQLite is sufficient for this baseline; it does not
require a vector database.

Make the saved data visible. Provide a Vue conversation-history view and a
session table or timeline, both populated through FastAPI from SQLite. Show
message order and time, plus exercise duration and stopped/completed status.
Any summary or chart must come from those records and must not imply a diagnosis
or improvement in mental health. During development, also inspect the schema,
relationships, and rows with an available SQLite viewer or read-only queries.
Compare the database, API response, and displayed history for the same fictional
conversation, including after a refresh and backend restart.

## Project folders

```text
project-root/
|-- README.md                 Project purpose and starting direction
|-- AGENTS.md                  Instructions for the coding agent
|-- .gitignore                 Local files to exclude from Git
|-- frontend/                  Vue interface and frontend dependencies
|-- backend/                   Python/FastAPI API and application logic
|   |-- .env                   Local secrets; ignored by Git
|   `-- .env.example           Configuration names with safe placeholders
|-- data/                      Local SQLite database and fictional fixtures
|-- docs/
|   |-- design-pipeline.md     Architecture, behavior, and design decisions
|   `-- verification.md        Checks to run and evidence of what happened
|-- prompts/
|   `-- 01-start.md            First scoped instruction for the agent
`-- handoffs/
    `-- current.md            Current state and next step for a new session
```

This map includes files to add as the project develops. The base folders and two root documents were created first. Leave
existing supporting files intact if you already have them. Add the ignore rules
before introducing credentials or runtime data; create environment files and
the SQLite database during implementation. Keep fictional fixtures separate
from runtime records and do not commit the working database.

## Later design workflow

The separate Figma and MCP activity covers building a small interface, bringing
it into editable Figma frames, and using a selected design to guide a Vue
revision. That work comes after this startup step and your initial design
guidelines. Figma edits do not automatically update application code.

## Run locally

Verified environment: Python 3.13.4, Node 25.6.0, npm 11.8.0. Dependencies are
project-local. The approved security update resolved Vue 3.5.47, Vite 6.4.6,
and @vitejs/plugin-vue 5.2.4. Use the lockfiles for reproduction.

From the project root, first-time setup:

```sh
python3 -m venv backend/.venv
backend/.venv/bin/python -m pip install -r backend/requirements-lock.txt
npm --prefix frontend ci
```

In terminal 1:

```sh
backend/.venv/bin/python -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8001
```

In terminal 2:

```sh
npm --prefix frontend run dev
```

Open http://127.0.0.1:5174. Stop each server with Ctrl+C. Both bind only to
localhost. Port 8001 is proxied by Vite; the older hotel app uses other ports.
SQLite is created at data/app.sqlite3 and excluded from source packages.
Do not put personal information into the demo. Fictional test records may be
visible in local history; a fresh setup starts empty. The local single-user demo
is not an authenticated multi-user service.

The first implementation increment proved /api/health and the browser round
trip before the interface expanded. Frontend build and automated checks have
passed; see verification notes for actual browser observations and limitations.

## Optional live provider

Mock mode needs no credentials. To configure live mode later, copy the safe
backend/.env.example to backend/.env and set OPENROUTER_API_KEY and a currently
available MODEL_ID ending in :free. Restart FastAPI. The file is excluded by
.gitignore; do not commit it. For this implementation, the existing local OpenRouter key was reused in the
ignored backend configuration; it is never included in the source package.
Availability and a successful live response are separate checks. The current
free model was checked against the registry and exercised with fictional data. Only fictional questions and scoped fictional session
records may be sent. Each two-stage question reserves two calls; the persistent
host budget permits at most 50. Budget errors are explicit. No hidden paid
fallback exists. History needs no model call. After a budget error, manually
select Mock mode; the UI never silently labels mock text as live.

## Checks

```sh
PYTHONPATH=backend backend/.venv/bin/python -m unittest discover -s backend/tests -v
npm --prefix frontend test
npm --prefix frontend run build
npm --prefix frontend audit
```

With the backend running, `backend/.venv/bin/python backend/tests/api_smoke.py`
checks real HTTP persistence, idempotency, and failed replies using fictional
records (it adds a conversation to the local database).

## Implementation ownership and current limits

- backend/app/models.py owns schema and connections.
- backend/app/controllers.py owns session saves and message transactions.
- backend/app/provider.py owns mock/live replies and checked read-only SQL.
- backend/app/main.py validates request bodies and exposes the API.
- frontend/src/pacing.js owns timing; App.vue presents the flow; api.js owns HTTP.

The model planner can select only two canonical SQL queries. This restricts
retrieval flexibility deliberately. Live generated wording still needs live
variation evaluation; id validation alone does not prove semantic grounding.
Support content is application-owned and US-specific; no worldwide coverage is
claimed. Figma MCP is unavailable, so sketches remain the temporary reference.
GitHub publication and clean-copy verification are complete. The separate reports
identify assessed source and evidence. Agent-operated recordings with synthesized narration are provided. Personal presentation and Canvas submission remain user actions; evaluation limits are documented.

## Timing fields

New session records store `entry_ms` separately from `active_ms` and `paused_ms`.
Entry/setup starts when the entry view is initialized (or returned to) and ends
when Start is selected; it includes optional reading, choices, or conversation.
It excludes server process startup and installation. Finish → Timing details
shows entry and pauses without adding them to the guided sequence. Historical
sessions recorded before instrumentation have a null entry_ms, not a fabricated
zero. These measurements describe software runs, not typical human task time.

Renderer interruptions are recorded as delay_ms, separately from pauses. Timing
details include them in guided elapsed time (active_ms + delay_ms), so an
automatic suspension cannot make application delay look like a voluntary pause.
An interrupted run can exceed the intended 90-second bound and must be reported
as such; the normal uninterrupted run remains approximately 60 seconds.

## Deliverables by part

- submissions/part-3.1/report.md — research and design.
- submissions/part-3.2/report.md — working app and safety evidence.
- submissions/part-3.3/report.md — integration/evaluation with finished demo and process links.

Each Canvas upload is the corresponding report.md. The source ZIPs are supporting
artifacts, not substitutes for the report file. See docs/recording-guide.md for
the recording provenance and personal presentation preparation.
