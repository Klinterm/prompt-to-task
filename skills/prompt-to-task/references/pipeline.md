# The pipeline

The one home for stages 0 to 7. Read it once per task. SKILL.md has the summary; prompting.md has
the requirements and the agent prompts; gates.md has the gates; swarm.md has the workers;
task-folder.md has the files; modes.md has what changes without agents.

## Terms

- **task**: one request with one deliverable, in one task folder.
- **task folder**: `tasks/<YYYY-MM-DD>-<slug>/` in the current folder (task-folder.md).
- **deliverable**: the result the user asked for (a document, a table, a plan).
- **subtask**: one piece of the work, done by one worker, written to one output file.
- **wave**: a set of subtasks that run in parallel; the next wave starts when this one is checked.
- **risk level**: low, normal or high, for one task (gates.md).
- **severity**: Critical, High, Medium or Low, for one finding. Write "high risk" or "severity
  High", never "High" alone.
- **gate**: a condition that stops the pipeline for the user (gates.md).
- **go**: the user's explicit yes in chat for one step.
- **outside fact**: a fact, figure, rule or published work that the user's inputs cannot prove
  (research.md).

## Why it is built this way

- Human attention is kept for what only a human can decide: the goal, the approach, the claims
  that carry the result, and anything that leaves the task folder.
- Review happens in layers. Each layer misses some things; few problems pass all of them.
- An agent must show evidence, not claim that it is done.
- A reviewer with fresh context finds what the author is blind to. Never give it the chat.
- Parallel workers are fast but drift apart. Shared inputs before, and one integration after.
- Author and reviewer agents can loop forever. Cap the rounds, and keep each round small.
- Every miss becomes a check at the stage that should have caught it.

## Severity scale

Critical, High, Medium, Low. The fresh reviewer and the fact checker define them for their area
in their agent files. "Medium or higher" decides a follow-up round and gate 4. "High or higher",
or a contest at Medium or higher, decides the validator (5c).

## What each reviewer gets

The table in prompting.md, part B, with its check before you send.

Reviewers are read-only. The lead writes their reports to `review/round-<n>.md`.

A missing agent type: never start a general agent in its place. Follow modes.md, "Find the mode". A
review without its agent does not count as a review.

## Which agent when

| Signal | Stage | Agent |
|---|---|---|
| a request, not a tiny task | 0 | scout |
| a plan, not in the quick lane | 2 | plan reviewer and domain expert |
| an outside fact or source, or a `[MISSING: ...]` source after a wave | 1, 3 | researcher |
| a subtask | 3 | one worker |
| a result | 5a | fresh reviewer |
| citations, outside facts or numbers in the result | 5b | fact checker |
| a root error class of severity High or higher, a contest at Medium or higher, or the lead's doubt | 5c | validator |
| a result | 5d | domain expert |
| a proposed lesson | 7 | validator in lesson mode |

## Agent models

Each agent file names its default model. The fact checker, the validator, the researcher and the
worker keep `inherit` (the main model): the result and its claims depend on them. The user may
choose other models in chat for this task; say once that a smaller model weakens the review.

## Cost estimates

In the PLAN `Cost:` line, count agent runs per model:
- the scout run (already named in the brief) and the researcher runs of stage 1;
- the reviews of stage 2, and a second plan review if a BLOCKING point is likely;
- the workers per wave, and one retry per wave;
- round 1 of stage 5: fresh reviewer, fact checkers, domain expert, and one validator per likely
  root error class;
- rounds 2 and 3: the reviewers that read again, and their validators.
Give a range, and put the high end in the go question. Scripts and exports cost no agent runs; list
them in `Scripts:`.

Check the setup once per session with `claude auth status`, only where that command exists. When it
needs an approval the user did not give, do not ask for it only for this: treat the setup as
unknown.
- a subscription plan: give agent runs and a rough token count, as plan usage. No price in money.
- API billing: give the price too, with the tokens and agent runs.
- unknown: give agent runs and tokens, and say that the price depends on the setup.

## Stage 0. Brief

See SKILL.md. Start the scout first (context.md, "Stage 0"), except for a tiny task. Risk follows
gates.md, "Risk level". The brief names the private material in `Limits:` so every later stage
knows what must never be searched for or shared.

## Stage 1. Understand

After the brief go: write `brief.md` and `context.md`, copy the connector files the user picked to
`inputs/`, and make text exports and data profiles (context.md, "Stage 1"). Read the inputs, the
exports and the skill sections. List what is known, what is missing and what needs an outside
source. Outside facts or sources: research.md. Private inputs never go into a web search: it holds
only public terms (gate 2).

## Stage 2. Plan

Write the PLAN block (SKILL.md). Split the work into subtasks (swarm.md, "Split"). Write the
shared inputs first: a glossary of key terms, an outline with section numbers, and the fact table
from stage 1. Start the plan reviewer and the domain expert in parallel, with the brief and the
plan. Check their reports:
- **Understood.** Each starts with `Understood:` and `Unclear:`. Another reading than the goal, or
  an unclear point that changes the approach, counts as BLOCKING.
- **Ready.** The plan reviewer ends with `Ready: yes` or `Ready: no, <what is missing>`. Ready
  means: every done-when item has a subtask and a planned proof, and every subtask has its inputs,
  its output file and its check. `Ready: no` counts as BLOCKING.
- A BLOCKING point: change the plan and review again, at most twice; then stop for the user.
Write the plan to `plan.md`. Show it with its `Cost:` line and wait for the go.

## Stage 3. Work and integrate

Run the waves (swarm.md). After the last wave, the lead integrates: one voice, the glossary terms,
one numbering, working cross-references, no duplicates, every `[MISSING: ...]` marker either
filled with a source or kept and listed. Keep one line, `Deviations from the plan:`, in `log.md`:
each part added, dropped or moved against the plan, with the reason, or "none". The integrated
result is the deliverable. Before it replaces an existing file of the user, make a version copy
(task-folder.md, "Versions").

## Stage 4. Prove

Two files, so that the lead's own verdicts never reach a reviewer who must judge fresh:

- `proof.md`: per done-when item its evidence and a status: `met`, `met (by hand)`, `not met` or
  `not verified`. Evidence is a count, a list, a recomputed number, or a quote of the requirement
  next to the place that meets it. Short work: one line per check. With R numbers: a table,
  `| R | Where it is met | Proof | Status |`. Only the lead, the fact checker and the user see it.
- `claims.md`: the claim map. One row per claim the result relies on, with its source ID, dataset
  or check, and a status (`sourced`, `computed`, `not verified`).

A check that fails goes back to stage 3; do not start the review on a result that fails its own
checks.

A check that cannot run (a command that is not allowed, a missing tool) does not stop the task. For
a short text or at most about 20 figures, count or recompute by hand with the working shown. The
status is then `met (by hand)`, never plain `met`, and the fact checker counts
again (private figures: the "figures only" run of the fresh reviewer, context.md).
More than that: the status is `not verified`. Go on to the review, and name each such check in the
delivery message. The one exception is a check on a large data file: there the task stops
(context.md).

## Stage 5. Layered review

- 5a `prompt-to-task:fresh-reviewer`: always. With private figures, also a second run with "figures
  only" (context.md, "Masked copy").
- 5b `prompt-to-task:fact-checker`: when the result has citations, outside facts or numbers. For
  a long result, split the claim list over at most 3 fact checkers in parallel; each gets the
  whole result and its own part of `claims.md`, and the first one also gets the "by hand" checks.
- 5c `prompt-to-task:validator`, without the reviewer's notes: one per root error class of
  severity High or higher, one per finding at Medium that the lead contests, and one when the lead
  doubts a finding. A root error class is one wrong fact, source or step that causes several
  findings: group them, write the classes in `review/round-<n>.md`, and give the validator all
  findings of the class. A High finding with another root gets its own validator; a class with one
  finding still gets one. Only what survives counts. Keep rejected findings with their reason.
- 5d `prompt-to-task:domain-expert` on the result: always.
- 5a, 5b and 5d run in parallel. 5c runs on their findings.
- 5e converge: every finding gets an ID and one answer (below). Three rounds with a new or
  reopened finding of severity Medium or higher means the approach is wrong: stop and rethink with
  the user.

### Finding IDs

`<prefix>-<round>-<n>`, for example FR-1-2. Prefixes: FR fresh reviewer, FC fact checker, DE
domain expert. The validator gives verdicts, not findings.

### Answers

- FIX: fixed in the next version.
- CONTEST: not fixed, with evidence the reviewer could check (a section, a source, a
  computation). "This was intended" is not evidence. The same reviewer sees it in the next round.
- ESCALATE: the evidence is out of the reviewer's reach, or the choice is the user's. At severity
  Medium or higher it goes to the user unsettled (gate 4).
- DECLINE: only for severity Low, with one line why.

### Follow-up rounds

A round 2 or 3 starts only for a FIX or a CONTEST at severity Medium or higher, or an ADJUST from
5d. In it, each reviewer with such a finding reads the new version, and the fresh reviewer reads
the whole result again as the final check. The fact checker reads again only the claims that
changed. Make every Low fix before the next round or the delivery.

### Loop rules

- A finding is settled when its own reviewer says FIXED or CONTEST ACCEPTED, and no other verdict
  in that round says NOT FIXED.
- A missing verdict line from a reviewer that ran counts as NOT FIXED.
- NOT FIXED reopens the finding under its old ID.
- A reviewer run that fails (an error, a timeout, an empty answer) gets one retry; then it is
  `not run: <reason>`, never "no findings", and the task stops for the user.
- Name the class of a repeated error, and fix all instances at once.

## Stage 6. Deliver

Write the delivery message: where the result is, which version, each done-when item that is not
met, not verified or met only by hand (with R numbers: the status of each one), each choice you
made yourself that shaped the result, what was checked, the counts from the fact checker, every
claim still `not verified`, every item under `Not checked:`, every open `[MISSING: ...]`, every
ESCALATE, and any file the reviewers could not read (a binary format without a text export).
Moving the result anywhere outside the task folder or the place the brief named, or sending,
sharing or submitting it, is gate 1: stop for the go.

## Stage 7. Learn

A finding of severity High or higher that the review found, and that an earlier stage could have
caught, is a miss: learning.md. End with `DONE` as the last line of `log.md`.

## Quick lane

For a small change to an existing result (a paragraph, a table, a fix of a reviewer finding the
user saw), or a tiny new task (one short output, about 300 words or fewer), when all of these
hold: low risk, no private input, no new outside facts, one output. Steps: a brief without a
scout; the work, without a plan review; 5a fresh reviewer, 5b when a claim changed, 5d domain
expert. A new input or an outside fact that turns up later moves the task out of the lane: write a
plan. Say "quick lane" in the brief, and give the cost (one worker or the lead, one review round)
in its `Done when:` or `Limits:` line; that line covers the cost (gate 8). Without an open
question, start the work right after you show the brief: no extra stop. Make the version copy
before the change, as always. A very short result also gets 5a and 5d, on purpose: two small runs.

## Rules

- Say which agents run and why, and what each found.
- One topic per task. A second deliverable is a second task folder.
- Keep the user's own wording of the goal in `brief.md`.
