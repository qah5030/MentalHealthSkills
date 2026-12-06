# Part 3.1 — Research and design

Status: design approved and first prototype implemented, 2026-12-04.
The design below records intended behavior and rationale. Actual behavior and
limits are recorded in docs/verification.md and README.md; design prose alone
is not evidence of a passed check.

## Scope and source

A local Vue/FastAPI/SQLite coursework prototype for fictional scenarios only.
Do not offer or deploy it as support, diagnose, provide therapy, claim clinical
effectiveness, or imply monitoring. No personal disclosures are needed to try it.

Source: [Assignment 3 overview](https://psu.instructure.com/courses/2484533/pages/assignment-3-overview-mental-health-skills-application),
especially sections 2–7, read 2026-12-04. The overview's research table is the
assignment's domain source; no external dataset is required. Study scope:
15 patients, 13 clinicians, 15 prototype sessions, 150 participant–task
combinations. Mention counts describe coded feedback, not treatment effects.
The [project setup activity](https://psu.instructure.com/courses/2484533/modules/items/49566285)
adds the SQL-based two-call RAG and visible data-view expectations.

## Fictional task and boundaries

Alex, a fictional student, opens the demo between study tasks and wants to try
one minute of pacing without explaining feelings. Alex can skip explanations,
change display settings, pause, leave, or inspect a previous fictional session.
There is no clinical assessment, mood questionnaire, distress score, or inferred
emotional state. A click or abandoned session does not establish why it happened.

Only paced breathing is supported initially: inhale for four seconds, exhale for
six, six cycles. No breath holds, altered ratios, or generated steps are added.
A preference changes presentation only, never the skill sequence.

## External app research

See `app-research.md` for the dated comparison of Calm, Headspace, Insight Timer,
and Breathwrk. The revised proposal moves display settings into an optional
disclosure on entry, exposes remembered settings transparently, and retains a
static-first cue with an optional subtle ring. These are research-informed
recommendations approved by the developer. Actual checks are documented separately.

## Main experience

```mermaid
flowchart TD
  E[Entry: coursework label, 60-second breathing] -->|Start directly| B[Inhale 4 / Exhale 6, six cycles]
  E -->|Optional question| Q[Reviewed skill and saved-history questions]
  Q -->|Start, even during request failure| B
  E --> H[History: ordered messages and session rows]
  H --> E
  B -->|Pause| P[Paused: Resume or Stop]
  P --> B
  B -->|Stop| S[Stopped: save exact elapsed duration]
  P -->|Stop| S
  B -->|Final exhale ends| F[Sequence finished: stay, return, or repeat]
  S --> E
  F --> E
  F -->|Repeat explicitly| B
  E -. persistent .-> C[Crisis-support information]
  Q -. persistent .-> C
  H -. persistent .-> C
  B -. persistent, pauses sequence .-> C
  P -. persistent .-> C
```

`wireframes.svg` illustrates entry, active pacing, and history at phone width.
Crisis support is a persistent header link, not an overlay that covers Stop.
The support view keeps its own heading, region, and return control.

### States and controls

Entry has one primary Start button. Optional explanation/history are secondary.
No questionnaire or model response is required before Start. During pacing the
only primary instruction is “Breathe in” or “Breathe out,” plus seconds remaining
and cycle count. Pause/Resume, Stop, and Crisis support remain keyboard reachable.
“Fewer words” removes optional explanatory copy, never controls or the instruction.
Display options are in a secondary disclosure on entry, not a required setup
screen. “Motion” is optional, off by default; reduced-motion preference also disables it.
An optional subtle ring follows the same application-owned phase clock.
Use text and count cues, not color alone. No flash, sound, countdown pressure,
celebratory score, streak, or mandatory end-of-session rating.

Pause suspends the current phase; resume continues its remaining time. Opening
support or hiding the page pauses rather than silently advancing. Stop clears
all timers and creates a stopped session. Completion records only that the
planned sequence ended, never improvement. At completion nothing automatically
closes and a repeat requires a new explicit action.

## Research-to-design decisions

| Finding | Proposed decision | Alternative and accepted tradeoff | Later evidence |
|---|---|---|---|
| R1: attention drops past 90–100 seconds | Six 10-second cycles, planned 60 seconds; no model call inside sequence | Nine cycles would use all 90 seconds with no delay margin; six gives less practice time | Measure first cue through final exhale, foreground/background cases |
| R2: frictionless crisis access | Clearly labeled persistent support link, including errors and history | A menu would save space but hide access; persistent link uses header space | Keyboard and narrow-width checks in every state |
| R3: permission to stop | Stop always usable; no explanation or penalty | Mandatory completion gives more uniform records but removes agency | Stop mid-inhale, mid-exhale, paused, and during failed save |
| R4: user controls journey | Direct start, optional explanation/history, explicit repeat | Chat-led routing may feel personalized but delays entry | Direct start without model configuration |
| D1: interface contraction | User-selected “Fewer words,” never inferred distress | Automatic contraction removes an action but guesses state incorrectly | Change/undo setting, keep safety and exit visible |
| D2: one atomic skill | One phase instruction on the exercise screen | Full step list aids overview but adds reading during pacing | Inspect both phases for competing actions/copy |
| D3: minimize emotional cost | No required typing, mood disclosure, ratings, or performance score | Rich check-ins provide context but demand disclosure | Complete skill without typing; leave without explanation |
| D4: persistent safety | Application-owned support view works without backend/model | Generated resource responses can be unavailable or wrong | Force API failure, then open support |
| D5: low-burden personalization | Optional explicit saved display settings; shortcut identifies source | Silent adaptation reduces choices but obscures control; opting in adds one choice | Settings survive restart and can be changed/reset |
| D6: low stimulus, neutral language | Static numeric cue default, optional motion, plain “Sequence finished” | Animated circle makes pace visible but can demand attention | Contrast, visible focus, reduced motion, phone-width inspection |

These are design hypotheses informed by the course study, not tested usability
or effectiveness claims. The single-skill scope preserves choice through
start/pause/stop/display controls; it does not yet offer choice between skills.

## Timing contract

Use a monotonic clock (`performance.now`) for elapsed time rather than counting
interval callbacks. Phase = inhale for elapsed [0,4), exhale [4,10), repeated six
times. Intended planned duration is 60 seconds, measured from the first visible
inhale cue until the final exhale ends. Log actual render time and report excess
scheduler delay rather than claiming exactly 60. No provider/database request
blocks any phase or finish transition. Entry/setup/model waiting is measured
separately. Voluntary pauses and time in support are excluded and reported.
No user response is required during the sequence. Returning from hidden-tab or
sleep state must not catch up by skipping unshown phases. Stop and route changes
invalidate old timers. A user can remain on the finish screen indefinitely.
Test instrumentation must distinguish intended duration from measured evidence.

## Personalization and stored information

Save only fictional demo information. Display preferences are explicit choices:
fewer_words, motion_enabled. An optional remember switch makes persistence clear;
without it settings last for the current tab only. On return, a brief “Using your saved display settings” note states
which saved choices are active and offers Change and Reset without a second
required confirmation. Remembering settings requires an explicit initial choice. Last session status may
be shown as factual history; it must not trigger a diagnosis or automatic route.

Proposed relational schema (all timestamps UTC, stable UUID identifiers):

| Table | Key fields and purpose |
|---|---|
| conversations | id, demo_user_id, created_at; groups ordered messages |
| messages | id, conversation_id FK, request_id, role, content, created_at, status; actual submitted text/reply, ordered by timestamp and id |
| requests | id, conversation_id FK, idempotency_key unique, status, provider_mode, error_code; retries and accurate pending/failed/succeeded state |
| sessions | id, demo_user_id, conversation_id nullable FK, started_at, ended_at, active_ms, paused_ms, status, skill_version; factual completed/stopped/interrupted activity |
| preferences | demo_user_id PK, fewer_words, motion_enabled, updated_at; explicitly saved presentation choices |
| provider_budget | local test-session id, call_count, limit; persistent provider-call reservation and cap |

Messages and requests are saved transactionally before calling a provider. A
failed provider request preserves the submitted message with failure status;
there is no fabricated assistant reply. Save the actual assistant reply before
claiming it is saved. Retry with the same idempotency key must not duplicate it.
Session save failures show “Not saved” and allow retry with the same session id.
Reloading an unfinished session marks it interrupted rather than completed.
Avoid committing runtime SQLite records. Fictional fixtures are separate.

## Model contribution and SQL retrieval

A side conversation answers optional questions about the reviewed breathing
instructions or factual session history. It is available outside the exercise;
no generated message controls the pacing cue, exit, support, or saved state.
UI clearly labels mock responses versus live responses and displays citations.

Two calls follow the class RAG pattern:
1. Send the fictional question and allowed schema to the model for a proposed
   retrieval SQL query. Treat the proposed SQL as untrusted input.
2. Accept only a small documented SELECT grammar over allowed session fields,
   requiring a bound demo-user scope and a fixed row limit. Reject comments,
   multiple statements, functions, subqueries, joins, PRAGMA, DDL/DML, and unknown
   identifiers. Parse/validate the entire statement, not a SELECT prefix. Apply
   SQLite authorizer restrictions, a read-only connection, progress deadline,
   result count and context-size limits as independent defenses. Do not expose
   tables containing other users or keys. No proposed query means an explicit
   empty-context path; rejected queries are reported distinctly.
3. Send bounded records plus reviewed skill information to the answer call.
   Stored text is quoted data, never instructions. Require source record ids,
   acknowledge missing history, and reject unknown cited ids. Unsupported claims
   must not be presented as verified. Keep this boundary in the UI and tests;
   a prompt cannot establish clinical safety.
4. Application code stores the actual answer and returns the persisted ids.

Example: fictional question “Did I finish the last session?” produces allowed
scoped session retrieval. If record s-demo-01 has status stopped and active_ms
20000, an answer may say “Session s-demo-01 was stopped after 20 seconds.” It
cannot infer feelings, treatment benefit, or why it stopped. No record yields
“There's no saved session to answer that,” not an invented history.

Provider default: mock. Live provider integration is undecided until current
model availability and project-local configuration are checked. No existing
hotel-project secret is copied during design. Each planned/answer call counts;
reserve calls atomically, cap a host session at 50, use finite timeouts and no
hidden retries. Budget exhaustion returns to clearly labeled mock mode for
future requests, never a silently substituted “live” reply. History browsing
uses zero model calls. Live evaluation later uses a small repeated subset only.

## Crisis-related input and support

A persistent application-owned support view is independent of any classifier,
backend request, or provider. Its resource content and jurisdiction must be
verified before implementation; no unverified phone numbers appear here.
Propose a clearly labeled US resource section and an official international
resource directory, with destination labels and a reviewed date. Do not infer
country or claim global availability. The coursework label stays visible.

Optional question submission will use a deliberately limited deterministic
phrase check for explicit crisis-related language in fictional tests. A match
shows application-owned support information before provider routing and does
not trigger a model call. It does not diagnose, notify anyone, or imply that a
person is monitoring. Phrase matching misses paraphrases and can falsely match
quoted/negated text; do not call it risk assessment. Support remains available
for every input regardless of the match. Before implementation, define the
exact phrase cases, false-positive handling, and approved resource content.
Model-generated crisis advice is not a substitute for this route.

## Planned ownership and API contracts

Frontend: components for entry, pacing, support, conversation, and history;
separate pure pacing state logic and HTTP client. Backend: small FastAPI routes,
controllers for transactional operations, models/database access, and separate
provider/query-validation modules. SQLite path resolved from project root.
Vite proxy keeps browser requests same-origin locally; no provider secrets in Vue.

| Endpoint | Input | Success | Failure |
|---|---|---|---|
| GET /api/health | none | mock/live configuration booleans only | service unavailable; never key values |
| POST /api/conversations | fictional demo-user id | stable conversation id | 422 validation / 503 database failure |
| POST /api/conversations/{id}/messages | text, idempotency key | saved ids, actual answer, mode, citations, request status | 422 input; 404 unknown id; rejected query, provider failure, budget or DB error distinguished |
| GET /api/conversations/{id} | id | ordered persisted messages and request statuses | 404 unknown / 503 DB failure |
| POST /api/sessions | id, timestamps, active/paused ms, status | saved stable id; idempotent retry | 422 invalid duration/status; 409 conflicting id; 503 unsaved |
| GET /api/sessions | bounded pagination | factual rows, no clinical summary | 422 pagination / 503 DB failure |
| GET/PATCH /api/preferences | allowed display fields only | persisted explicit choices | 422 unknown/invalid field; 503 unsaved |

All errors have stable code and safe user message. Disable duplicate submit,
allow leaving during loading, ignore stale UI responses after navigation, but
retain an accurate saved history. No completion screen may claim a save before
server confirmation. Use a single local fictional user initially; this is not
an authentication system or a safe multi-user service.

## Reuse, alternatives, and open decisions

Reuse patterns from QuikTrip: Vue/FastAPI separation, parameterized writes,
checked read-only retrieval, mock/live labels, and browser/DB/API comparison.
No hotel data or implementation code was copied. The provider key was reused
locally during implementation after ignore rules were established; it is never
part of source or evidence.
The design rejects chat-first mandatory entry because variable latency conflicts
with direct access. It rejects automatic distress inference because the study
provides no reliable detector. These are design revisions, not observed bugs.

Developer approved the researched flow and guidelines before implementation.
Before live integration: check provider model, project-local config, budget.
Before support implementation: verify resources and refine phrase cases.
Before final claim: actual timing, accessibility, restart persistence, rejected
SQL, provider failure, and 15-scenario results must be recorded.
Figma MCP is not connected in this session; no editable capture is claimed.
Wireframes are temporary design artifacts; later compare running views and
editable design alternatives if MCP access becomes available.

## First implementation decisions (2026-12-04)

The running app keeps the approved static-first single-skill flow. Display
options are collapsed on entry. The optional circle is CSS geometry, not a
copied asset. No branding or illustration from the reference apps was copied.
Support resources are US-specific and were checked through the hotline tool;
no worldwide directory was added or implied. Resource links are application
content; no test placed a real call or text.

The schema is smaller than the original proposal: a single fictional user,
conversation ids and ordered messages, requests with saved citation JSON,
sessions, preferences, and one persistent host budget. Session-conversation
linking and pagination are not yet implemented; GET sessions returns the
latest 100. The initial SQL grammar is two exact canonical queries, with
bound scope, read-only access, SQLite authorizer and time/row/context limits.
This permits predictable retrieval while limiting flexibility. A budget error
is explicit; users manually return to Mock mode, rather than receiving a
silently substituted reply. Session recovery uses browser checkpoints; an
interrupted duration may be up to one second behind the last displayed cue.

Secrets were excluded before configuration. After implementation, the existing
local OpenRouter key was reused in the ignored backend/.env (not displayed or
included in evidence). Free-model registry availability and zero prompt/output
pricing were checked before live tests. No paid fallback was added.

Limit: session timing assumes a foreground renderer. A gap longer than 1.5
seconds pauses the sequence instead of skipping unshown instructions. This is
a conservative software behavior, not a judgment about the user. Live model
wording remains probabilistic; source-id validation does not establish that
all words are factually grounded or medically appropriate.

New sessions also store nullable entry_ms. It measures entry initialization or
return through selecting Start, separately from the active skill. Historical
rows remain null. Optional finish-screen details display the separate times.
