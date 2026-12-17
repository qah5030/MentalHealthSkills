# Assignment 3.2 — Working Application and Safety

Repository: [https://github.com/qah5030/MentalHealthSkills](https://github.com/qah5030/MentalHealthSkills) (public for grader access)

Assessed code commit: [995ebf603f20032e949794852df92722c71576d2](https://github.com/qah5030/MentalHealthSkills/commit/995ebf603f20032e949794852df92722c71576d2)

The working Vue/FastAPI/SQLite prototype lets a fictional user start six rounds
of four-second inhales and six-second exhales, pause, resume, stop, and review
local records. The model is optional and stays outside the exercise sequence.

A full browser run completed in 60.0 active seconds (60.001 seconds between
recorded start/end timestamps). The final version also records setup separately;
a short browser check showed 0.2 seconds setup and 0.3 seconds active. These are
automated-run measurements, not typical human task times. Renderer interruption
delay is included in guided elapsed time rather than disguised as a chosen pause.
Long interruptions can exceed the intended bound and are reported as a limit.

The independent US crisis-information view was available during a simulated
provider failure and with the backend stopped. Opening it during an exercise
paused the sequence; returning did not automatically resume. No real call or
text was placed. The phrase trigger is deliberately limited and is not risk
assessment; the persistent route does not depend on it.

SQLite stores actual messages, request status, session outcome and timing, and
explicit display settings. Completed, stopped and interrupted outcomes are
separate. Database and API records matched the browser history after refresh
and restart. Failed requests did not fabricate assistant replies. A stopped
backend produced Not saved; retrying after restart saved the same record once.

Live OpenRouter replies used nvidia/nemotron-3.5-super-vl:free with checked SQL
retrieval. Nine fictional questions reserved 18 provider calls. Mock mode is
labeled and needs no key. A live retrieval mistake was found and corrected:
selecting only the newest stopped session missed an older completed session.
The revised query, scope trace, and repeat checks are documented below.

Evidence:

- [Full verification and scenario observations](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/verification.md)
- [Completed exercise screenshot](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/completed.png)
- [Separate timing screenshot](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/final-timing.png)
- [Database/API evidence](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/persistence-evidence.json)
- [Crisis access after request failure](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/support-after-failure.png)
- [Honest failed-save state](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/failed-save-fixed.png)
- [Corrected live retrieval evidence](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/live-retrieval-regression.json)
- [Phone-width layout](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/mobile.png)
- [Clean-copy verification](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/clean-check.md)
- [AI-use disclosure](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/AI-USE.md)

The final code passed 17 backend tests and five frontend tests, a production
build, and fresh-database HTTP checks. Limitations include single-user local
scope, recent-record retrieval limits, incomplete screen-reader/OS-sleep testing,
and probabilistic model wording. No real distressed person was involved.

Current public repository refresh: final demonstration and process evidence are linked in the [Part 3.3 report](https://github.com/qah5030/MentalHealthSkills/blob/assignment3-prototype/submissions/part-3.3/report.md). Earlier milestone evidence remains identified by its original assessed commit.
