# Assignment 3.3 — Integration, Evaluation, and Demonstration

**Recording links are still needed before this part is complete.**

Repository: [https://github.com/qah5030/MentalHealthSkills](https://github.com/qah5030/MentalHealthSkills) (private)

Assessed code commit: [995ebf603f20032e949794852df92722c71576d2](https://github.com/qah5030/MentalHealthSkills/commit/995ebf603f20032e949794852df92722c71576d2)

The integrated application combines the guided exercise, factual session and
conversation history, explicit presentation preferences, and bounded model
retrieval. The initial design was refined through implementation and testing:
settings moved into optional disclosure, source scope became visible, and setup
and renderer interruption timing were separated from active pacing and pauses.

Evaluation covers twenty fictional scenarios with expected and observed results,
including the testing layer and remaining limits. Three explicit checks address
independent crisis access, application-owned sequence/timing, and honest
persistence. Routine checks use mocks and temporary databases. The final source
passed 17 backend and five frontend tests, a production build and fresh-database
HTTP checks. A clean clone installed from the lockfiles without credentials or
the working database and operated in mock mode.

Live samples used a small selection of fictional questions, including repeated
history and skill questions. Eighteen provider calls were reserved, below the
50-call host cap. These are separate from the deterministic mock checks.

The most useful finding was a retrieval error. A source id and valid SQL looked
reassuring, but the newest stopped record did not answer a question about an
older completed session. The model falsely generalized to “no saved session.”
The correction added completed-session retrieval, removed the single-row choice,
recorded query/record scope, and constrained partial-history wording. A regression
test, two repeated live questions and a browser rerun cited the completed
60-second record correctly. The original failure remains in the evidence.

This does not prove every future answer will be grounded. Other limits include
actual OS-sleep behavior, comprehensive screen-reader testing, multi-tab
concurrency, and real-world suitability. No clinical outcome was tested.

Evidence and explanation:

- [Twenty scenarios, observations and three behavior checks](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/verification.md)
- [Clean-copy procedure and results](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/clean-check.md)
- [Machine-readable clean-copy results](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/clean-copy-result.json)
- [Original live failure](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/live-browser.png)
- [Corrected browser answer](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/live-retrieval-fixed.png)
- [Repeated live checks and retrieval trace](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/evidence/live-retrieval-regression.json)
- [Timing code to explain](https://github.com/qah5030/MentalHealthSkills/blob/995ebf603f20032e949794852df92722c71576d2/frontend/src/pacing.js)
- [SQL boundary to explain](https://github.com/qah5030/MentalHealthSkills/blob/995ebf603f20032e949794852df92722c71576d2/backend/app/provider.py)
- [Recording walkthrough and code-explanation guide](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/docs/recording-guide.md)
- [AI-use disclosure](https://github.com/qah5030/MentalHealthSkills/blob/43a682e5cfed6031959fbd8a26bd4061fe83d9ea/AI-USE.md)

Finished-application demonstration: **pending — add accessible video link**.

Process screencast (actual failure, evidence, decision and code explanation):
**pending — add accessible video link**, or use one combined recording with
clearly identified sections.

No recording or Canvas submission is represented as completed. After adding
the links, verify playback and instructor repository access before submission.
