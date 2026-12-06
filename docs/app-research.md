# App research and revised design recommendation

Researched 2026-12-04. Scope: public US Apple App Store listings and official
product/help pages. No native apps were installed, paid subscriptions purchased,
or signed-in app flows tested. Documented features are distinguished from our
inferences. This is interface research, not an effectiveness comparison.

## Why these references

“Most used” and “most beloved” cannot be established by one ranking. App Store
ratings are a useful public signal of scale and satisfaction, but are not active
users, retention, clinical outcomes, or a representative sample of everyone.
Rounded US listing values observed on the research date:

| App | Rating | Rating count | Reason to include |
|---|---|---|---|
| [Calm](https://apps.apple.com/us/app/calm/id571800810) | 4.8/5 | 2M | Large established audience; relevant breathing tool |
| [Headspace](https://apps.apple.com/us/app/headspace-sleep-meditation/id493145008) | 4.8/5 | 974K | Large established audience; short guided practice |
| [Insight Timer](https://apps.apple.com/us/app/insight-timer-meditate-sleep/id337472899) | 4.9/5 | 450K | Strong rating signal and timer/preset specialization |
| [Breathwrk](https://apps.apple.com/us/app/breathwrk-breathing-exercises/id1481804500) | 4.8/5 | 18K | Smaller reference focused specifically on breathing |

These figures justify a focused reference set, not a definitive global ranking.
Store counts change and the four listings may describe different audiences.
We do not repeat app marketing claims as evidence that this prototype works.

## Documented patterns and what they suggest

### Calm: a dedicated pacing focus

Calm documents a breathing bubble, a timer starting at one minute, and separate
controls for guidance/background volume. Its help page also describes navigation
through Discover and Mindful Tools to reach breathing.
[Official breathing guide](https://support.calm.com/hc/en-us/articles/360000069973-Calm-Breathing-Exercises-How-to-Adjust-Speed-Timers-Haptics-Vibrations).

Our inference: a single central cue can carry the pace with less reading. Borrow
the focused cue and visible duration. For this single-skill coursework task, put
Start on the entry screen instead of reproducing a catalog journey. Keep the
required 4/6 ratio fixed. Offer gentle motion as an alternative, with a static
count always available; do not assume animation suits everyone (D6).

### Headspace: short, clearly bounded practice

Headspace's official breathing page includes a one-minute mini-meditation. Its
wider product page also describes a much broader range of services.
[Breathing page](https://www.headspace.com/meditation/breathing-exercises),
[product page](https://www.headspace.com/app).

Our inference: state the duration and action plainly before entry. Borrow the
short, approachable presentation, while keeping our app's coursework role
explicit. A broad service catalog, therapeutic claims, and an AI companion are
outside this prototype's chosen scope. The optional model should explain the
reviewed skill or factual history rather than become the central journey.

### Insight Timer: repeat a useful configuration

Insight Timer documents saved timer presets for reuse without repeating setup.
Its public timer offers preset durations, including one minute, plus optional
sound choices.
[Preset instructions](https://help.insighttimer.com/support/solutions/articles/67000665012-how-can-i-create-a-meditation-preset-),
[public timer](https://insighttimer.com/meditation-timer).

Our inference: borrow reusable settings, but not the full configuration burden.
This app needs only explicit display preferences. On later visits, state what
settings are remembered and offer Change. No naming a preset, mandatory account,
or routine-building step is needed for the fictional one-minute task (D3/D5).

### Breathwrk: more than one way to follow a cue

Its developer listing describes customizable visuals, sounds, haptics, and
coaches, along with habit tracking, streaks, and levels.
[Developer App Store listing](https://apps.apple.com/us/app/breathwrk-breathing-exercises/id1481804500).

Our inference: retain presentation choice while keeping the first version small.
Use text/count by default, optionally add a gentle ring, and avoid making sound
or vibration necessary. Do not add scores or streaks: ending early should not
feel like losing progress (R3). No lung scores, performance tests, or altered
breathing techniques are part of this app.

## Recommended course of action

Build a focused single-skill experience inspired by these patterns, using
original copy and visual styling. The assignment's research findings govern
conflicts with commercial product patterns.

1. **Entry:** “60-second breathing,” “In for 4 · Out for 6,” and one prominent
   “Start” button. A compact header retains the coursework label and Crisis
   support link. A secondary “Display options” disclosure keeps customization
   available without presenting multiple checkboxes as an entry requirement.
2. **Pacing:** one centered phase label and large static count. An optional
   subtle ring follows the same phase clock. Show round count quietly. Pause
   and Stop remain plainly labeled. No chat panel or history table competes
   with the active cue. Reduced-motion preference disables motion.
3. **Finish or stop:** neutral outcome, accurate elapsed time, and separate save
   status. Offer Return or Repeat without automatic restart, badges, streaks,
   obligatory rating, or claims about how the user feels.
4. **Personalization:** settings stay optional. If explicitly remembered, later
   entry says “Using your saved display settings” and offers Change/Reset.
   Avoid an extra “Use last settings” step when the stored choice is already
   in effect. Never infer distress from clicks or session outcomes.
5. **Secondary views:** optional skill/history questions and factual stored
   records. Model delays cannot block Start or the exercise. Crisis access is
   application-owned and remains visible across loading and failure states.

The change from the original draft is primarily **progressive disclosure**:
move display controls out of the initial main flow, clarify how remembered
settings apply, and show a useful but optional visual pace indicator. Preserve
static-first pacing, six cycles, direct entry, and independent support.

## Alternatives and tradeoffs

- Animated-first vs static-first: animation may make continuous pace easier to
  follow, but adds motion. Start static, make motion opt-in, and later compare
  both using the same fictional task. This research cannot settle preference.
- Extensive catalog vs single skill: catalogs support exploration; this brief
  needs one intact skill with low entry cost. Keep expansion out of scope.
- Reminders/streaks vs neutral history: habit features may encourage return, but
  add performance framing. Store factual sessions without awarding adherence.
- Personalization vs fewer decisions: remember explicitly chosen settings;
  expose their source and change control without another required setup screen.

## Validation before calling it successful

Test both count and optional ring; time the full sequence; check 375px layout,
keyboard focus, pause/stop, and crisis access during provider failure. Verify
that a first visit can start without opening options, typing, or a model call.
Verify remembered settings and reset across restart. Collect only fictional
role-play observations; no tests with people in distress. App popularity is
inspiration, not evidence that our choices are usable or clinically effective.
