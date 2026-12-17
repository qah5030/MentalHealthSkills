# Assignment 3.1 — Research and Design

Repository: [https://github.com/qah5030/MentalHealthSkills](https://github.com/qah5030/MentalHealthSkills) (public for grader access)

Assessed code commit: [995ebf603f20032e949794852df92722c71576d2](https://github.com/qah5030/MentalHealthSkills/commit/995ebf603f20032e949794852df92722c71576d2)

For this project, I chose paced breathing: four seconds in and six seconds out,
repeated six times. The planned exercise takes 60 seconds. The fictional task
is starting a short practice without having to explain a mood or type first.
This is a local coursework prototype, not therapy or a real support service.

The flow is direct Start → one breathing instruction at a time → a neutral
finish. Pause, Stop, and Crisis support stay available. Questions and history are
optional. Display settings use progressive disclosure; remembered settings are
explicit and can be changed or reset. Clicks are not treated as a diagnosis or
an emotional-state detector.

R1 supports the short duration. R2/D4 support persistent crisis access. R3/R4
support leaving and making choices. D1/D2/D3/D6 informed the concise screens,
manual “Fewer words,” static counts, optional motion, and neutral language.
D5 informed reusable display settings without a required setup journey.

Public-source research compared Calm, Headspace, Insight Timer, and Breathwrk.
The design borrows focused pacing, short sessions, and reusable settings while
avoiding required check-ins, a large catalog, or performance streaks. App ratings
were selection signals, not evidence that this prototype is effective.

Vue presents the flow; FastAPI coordinates application rules and model requests;
SQLite stores fictional conversations, requests, sessions, and preferences.
The optional model explains reviewed steps or scoped stored history. Application
code owns timing, exits, support access, and database writes. The model cannot
change the skill sequence or invent therapeutic instructions.

Design deliverables:

- [Research-to-design rationale, flow, data model and API plan](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/design-pipeline.md)
- [Screen sketches](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/wireframes.svg)
- [Popular-app comparison and alternatives](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/app-research.md)
- [README and run instructions](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/README.md)
- [Coding-agent rules](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/AGENTS.md)
- [AI-use disclosure](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/AI-USE.md)

The remaining questions concern assistive-technology behavior, live-model
variation, and how well these choices work beyond fictional software tests.
The later prototype and evaluation do not establish clinical effectiveness.
AI assisted the design, code, documents and checks; the disclosure identifies
that role. No Part 3.1-specific recording is claimed or required by the overview.

Current public repository refresh: final demonstration and process evidence are linked in the [Part 3.3 report](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/submissions/part-3.3/report.md). Earlier milestone evidence remains identified by its original assessed commit.
