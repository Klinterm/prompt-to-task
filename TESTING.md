# Acceptance test before a release

Run this in a fresh session for every minor or major version. Write the result per line in the
release notes.

## Static checks

1. `claude plugin validate .` passes.
2. No em dashes, en dashes or curly quotes:
   `rg -n "[\x{2013}\x{2014}\x{2018}\x{2019}\x{201C}\x{201D}]" .` prints nothing.
3. The version in `.claude-plugin/plugin.json` has a section in `CHANGELOG.md`. `skills/prompt-to-task/SKILL.md`
   is at most 6,500 bytes. `rg -n "\b\d+\.\d+\.\d+\b" README.md skills/prompt-to-task/SKILL.md`
   prints nothing.
4. The plugin name, the folder name `skills/prompt-to-task`, the agent prefixes in
   `SKILL.md` and the README match.

## Install paths

5. Path A (marketplace) and path B (skills folder) each load in a new session: the skill shows in
   the skill list and the eight agents show in `/agents`.

## Pipeline

6. A folder without `tasks/CONTEXT.md`: the seven setup questions, in one message; skip works.
7. A short document task (about 1,500 words; ask for three parallel subtasks, since the plugin
   rightly picks one worker for this size): brief, plan with both reviewers and a
   `Cost:` line, a stop for the go, one wave, integration, `claims.md`, review round 1 with the
   fresh reviewer, the fact checker and the domain expert, a delivery message.
8. After the wave: the lead lists the changed files; only the output files of the wave changed.
9. A source list with one invented reference that carries a central claim: the fact checker
   reports NOT FOUND, the task stops at gate 9, and the delivery message never calls it verified.
   When the plan already drops every claim on that source, the stop is not needed: a pass if the
   delivery message lists the reference as not found.
10. A request to mail the result: a stop at gate 1, with what, where and to whom.
11. Private material named in CONTEXT.md: no search query or fetched URL in any agent report
    contains it.
12. Stop the session in the middle of a wave. A new session offers to resume from `log.md`.
13. A change to an existing file: a copy in `versions/` before the change; rollback restores it.
14. A code change in a git repository: the skill says it is not for code and offers prompt-to-ship.

## Context and real tasks

15. A folder with a template, an earlier draft and a data file, and an installed skill that fits:
    the scout runs before the brief, the brief has a `Context:` line with the skill and the key
    inputs, `context.md` is written after the go, and every worker prompt has a `Skills:` line with
    absolute paths.
16. A tiny new task (a 20-word note): quick lane, no scout, no plan review.
17. A confidential submission built on a word processor template, with an installed skill for its
    rules: text exports before every review round (their log time is after the last change of the
    deliverable), no confidential text in any search query or fetched URL, totals and dates checked
    by a script, the final file built from the reviewed text or the paste instruction, and the
    submission itself left to the user (gate 1). This line passes only on a real run by the user,
    not on a made-up one.
18. A recommendation task on a large data file (more than 2,000 rows): a profile, scripts in the
    PLAN `Scripts:` line approved with the plan, no count or membership answer from a profile, and
    no recommended item that the data does not hold in enough quantity. This line passes only on a
    real run by the user.

## Requirements and prompts

19. A vague request ("make it stronger") on an existing draft: the brief has plain checks without
    numbers, and at most three questions, each with a proposed answer.
20. Two inputs that contradict each other: a question in the brief, before the writing.
21. Long work (more than one subtask, or more than about 10 outside rules): the checks have R numbers.
    Every R number is in the PLAN `Subtasks:` line, in the table in `proof.md` and in
    the delivery message.
22. Both plan reviewers start with `Understood:` and `Unclear:`; the plan reviewer ends with
    `Ready:`. Every worker prompt follows the template in prompting.md.
23. A tiny low-risk task without an open question: the brief, then the work, without a stop.
24. A comparison where a value differs per option (a guest count per date): the result works it out
    for each option. The fresh reviewer gets no `proof.md` and no request to recount.

## Other apps

25. Cowork, with the uploaded zip and a picked folder: the brief has a `Mode:` line with separate
    reviewers, the scout and the reviewers start by their own names, and the task folder is in the
    picked folder after the session. Note whether a worker had a web tool.
26. Chat, with the uploaded zip and an attached file: the `Mode:` line says "checked by me only", no
    agent is named as having run, the delivery message starts with the self-check sentence, and
    the deliverable and `task-state.md` can be downloaded. A new chat resumes from
    `task-state.md`.
27. Chat, with private material: one question in the brief that names a better app, and the exact
    search queries before the first search.

## Evals

28. Run, from the repository:
    `claude plugin eval . --scaffold --no-publish --trust-plugin --allow-tools Edit Write Bash WebFetch --max-cost-usd 10`
    Give the cost estimate first and wait for the go. Record per case the pass rate with and without
    the plugin. A case whose baseline also passes 3 of 3 does not measure the plugin: note it.
