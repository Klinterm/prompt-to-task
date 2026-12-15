# The task folder

Read at stage 0. The task folder replaces git: it holds the state, the versions and the history of
one task.

## Layout

In the current folder:

```
tasks/
  CONTEXT.md                 context for every task in this folder (setup)
  LESSONS.md                 lessons from earlier tasks (learning.md)
  <YYYY-MM-DD>-<slug>/
    brief.md                 the brief, with the user's own words of the goal
    context.md               the scout's index of inputs, skills and rules (context.md)
    plan.md                  the plan after review
    log.md                   one line per step; the resume point
    inputs/                  copies of connector files the user picked (private)
    exports/                 text exports, data profiles, script outputs (private when the source is)
    scripts/                 scripts the lead wrote, named in the plan
    shared/glossary.md       terms every worker uses
    shared/outline.md        the structure of the deliverable
    facts.md                 outside facts and sources (research.md)
    claims.md                claim map (stage 4)
    proof.md                 evidence per done-when item; not for 5a and 5d (stage 4)
    masked/                  masked copies for the agents with web tools (context.md)
    work/<ID>-<slug>.<ext>   one output per subtask
    result/                  the integrated deliverable, unless the brief names another place
    versions/v<N>/           copies before each change
    review/round-<N>.md      the reviewers' reports and the answers
```

The slug is a few words of the goal, lowercase, with hyphens. Create only the files a stage needs.

## Setup: CONTEXT.md

When `tasks/CONTEXT.md` is missing, ask these questions in one message, and write the answers.
An empty answer is "none". The user may skip setup.

1. What kind of work happens in this folder, and for whom (the usual audience)?
2. Language and style: the language of the results, a style guide, a citation style.
3. Where the results go: a venue, a client, an internal team; and its rules (a template, a word
   limit, a required structure). Venue rules come from the user or a file they point to.
4. Sources: the region and period that count, sources to prefer, sources to exclude.
5. Integrity: authorship, how the use of AI tools is disclosed, originality and data
   availability rules. The skill follows these; it never decides them.
6. Private: material that must never go into a web search, to an outside service or to another
   person (unpublished data, client names, personal data). Claude itself reads the files you give
   it, as in any chat: leave out what even Claude may not read. Two more questions on it: may this
   material appear in the result? And may a result that holds it be mailed, shared or submitted? A
   result that holds it and may not be shared is a draft for the user only: say so in the brief.
7. Sync: may task folders sit in a folder that a cloud drive syncs? When the answer is no and the
   current folder is synced, say so before the first task.

`CONTEXT.md`, `LESSONS.md`, `inputs/` and `exports/` may hold private material. The pipeline never
sends or shares them. Temporary files are already in the app's sandbox: see modes.md, "Temporary
files". Whether `tasks/` goes into a shared folder or a repository is the user's choice: say so once
at setup.

A folder synced by a cloud drive can lock files while many workers write. When the task folder sits
in one and a wave fails on a locked file, say so and suggest a local folder. Sync can also change
modification times, so the check after each wave (swarm.md) may flag files no worker touched, or
miss one. In a synced folder, compare the inputs with their copy in `versions/v0/` as well.

## Versions

- Before wave 1, copy every existing input file the plan names to `versions/v0/` (swarm.md).
- Before the lead changes the deliverable, or any existing file of the user, copy it to
  `versions/v<N>/` with the next number, and add a line to `log.md`.
- Only the lead makes and restores versions. Workers never touch `versions/`.
- Text files and binary files (a word processor file, a spreadsheet, an image) are copied whole.
  For a binary file, a reviewer gets a text export when the lead can make one; otherwise say that
  the review is limited to what the agents can read.
- Version numbers belong to `versions/`, not to the deliverable. Each version line in `log.md`
  says what the copy holds, for example `v3 = result before round 2 fixes`. The delivery message
  names the live state by its last copy: "live = after v3, with round 2 fixes".
- **Rollback:** copy `versions/v<N>/` back, add a line to `log.md`, and tell the user which version
  is live.
- Never delete a version unless the user asks.

## Log

`log.md` has one line per step, newest last:

```
<YYYY-MM-DD HH:MM> <stage> <what> <status>
2026-12-13 14:02 stage-3 wave-1 S1 done
2026-12-13 14:02 stage-3 wave-1 S2 retry: done-when not met (word count 410 of 800)
2026-12-13 14:20 stage-3 version v2 before integrate
```

Every line starts with the date and the time (hours and minutes): resume and the file check after a
wave depend on it. The last line of a finished task is `DONE`.

## Resume

A session can stop in the middle of a wave. When a task folder has a `log.md` whose last line is
not `DONE`:
1. Show the last five lines and the stage it reached.
2. Offer to resume. On yes: rerun every subtask of the open wave that has no `done` line (its
   output file may be partial: copy it to `versions/` first), then go on.
3. Never redo a stage that the log marks done, unless the user asks.
