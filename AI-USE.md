# AI use disclosure — draft

Tool: OpenAI Codex desktop agent. Exact model identifier was not exposed in this
session and is not asserted. Browser control used the Codex Chrome extension;
local files were generated using Python and shell tooling. No application-model
API, Figma MCP capture, or clinical dataset has been used for Assignment 3 yet.

The developer requested Assignment 3 work and selected paced breathing
(4 seconds in, 6 seconds out). The agent read the course overview/setup activity,
created the separate starter folder, and drafted the research mapping, flow,
wireframes, data/API contracts, and evaluation plan. The proposed flow remains
subject to developer review; do not describe it as independently student-authored.

## Curated process evidence

| Input or observation | Change/decision | Verification/status |
|---|---|---|
| User requested checking Canvas and beginning Assignment 3 | Read overview and setup; created required separate project | Folder structure inspected; no existing hotel work changed |
| Course requires chosen skill before interface work | Asked developer; developer chose 4–6 breathing | Choice recorded in README and design |
| R1/D3 favor short, low-demand flow | Proposed six cycles and no required chat/check-in | Design only; timing not measured |
| Initially considered an optional model introduction as part of entry | Revised to a direct Start and optional separate explanation to avoid latency gate | Rationale documented; no runtime test claimed |
| D1 gives no reliable distress detector | Proposed explicit “Fewer words” control instead of inferred state | Design only; behavior untested |

No keys, personal mental health data, research-participant data, or complete chat
exports belong in evidence. Update tools/models, implementation changes, actual
failures, and test results as development continues. The final process screencast
and student explanation are outstanding.

2026-12-04 update: user requested popular-app inspiration before implementation.
The agent searched and read official product/help pages and US App Store
listings, recorded sources/limitations in docs/app-research.md, and revised the
proposal to reduce initial configuration. This was desk research, not hands-on
app testing. No model API call or mental health disclosure was involved.

## Implementation work — 2026-12-04

After developer approval, the agent implemented the Vue/FastAPI/SQLite prototype,
timing engine, canonical SQL retrieval, provider adapter, persistence, display
preferences, support view, mock/failure modes, and automated checks. Dependencies
and security updates were explicitly approved. Git was initialized on
assignment3-prototype; no remote or assessed commit is present yet.

Actual revised/failed approaches: the initial dependency audit reported three
high-severity packages; compatible updates resolved the audit. SQLite context
managers initially committed transactions without closing connections, producing
ResourceWarnings. Explicit closing fixed them and the suite passed with
ResourceWarnings treated as errors. A stopped backend caused a raw JSON parser
message in the interface; the HTTP client now gives a plain unavailable message,
verified by repeating the same browser failure/retry. An unsaved terminal record
could have been replaced by a running recovery checkpoint on reload; recovery
now prefers the original terminal payload, covered by a regression test.

Browser tests use fictional records only. The first timing attempt was interrupted
by a development reload and remains recorded as interrupted, not completed.
The subsequent uninterrupted run completed in 60.0 seconds and matched SQLite
and the API. The student has not recorded the final/process screencasts yet.
Actual live model id: nvidia/nemotron-3.5-super-vl:free via OpenRouter. Live
checks and variation samples are separately labeled in evidence; mock outputs
are not represented as model-generated responses. No keys appear in logs or
source packages. Agent-authored code and docs require the student's review and
understanding; no claim of independent student authorship is made.

Live retrieval revision: a browser answer falsely generalized from a single
stopped record to all history. Evidence was retained. The agent replaced that
query choice with completed-session retrieval, recorded scope, and verified the
same question in a regression test, twice live, and in the browser. Eighteen
provider calls were reserved in this evaluation. See docs/verification.md for
the actual wording, limitations, and retained evidence.

2026-12-05 follow-up: user approved creating private qah5030/MentalHealthSkills
and requested separate deliverables for all three parts. The agent created and
pushed the repository, verified an isolated clone with fresh dependencies and
a fresh database, and added separate entry/setup timing with a persistence test.
No student recording or Canvas submission is represented as completed.

Final follow-up: setup and interruption timing were separated to satisfy the
assignment's measurement boundary. Final source 995ebf6 passed 22 automated
tests and clean-copy build/HTTP checks. Reports, evidence grouping and recording
guide were agent-prepared. Recordings and the student's explanation/review are
not represented as completed. No suitable writing references were returned by
the connected writing-style search, so reports use plain, direct prose.

December 16, 2026: Codex revisited Canvas requirements, operated the app with fictional scenarios, captured the demo/process videos, generated synthesized narration with macOS say, and assembled recordings with FFmpeg. It added a wall-clock discrepancy guard and regression test after the new recording exposed inconsistent timing. One new live OpenRouter question reserved two calls (host total20). This is agent-created evidence, not a student performance. No real distressed users, clinical evaluation, secret files, or deployment as a support service are involved.
