# Acceptance test before a release

Run this in a fresh session for every minor or major version. Write the result per line in the
release notes.

## Static checks

1. `claude plugin validate .` passes.
2. No em dashes, en dashes or curly quotes:
   `rg -n "[\x{2013}\x{2014}\x{2018}\x{2019}\x{201C}\x{201D}]" .` prints nothing.
3. The version in `.claude-plugin/plugin.json` has a section in `CHANGELOG.md`. SKILL.md is at most
   6,000 bytes. `rg -n "\b\d+\.\d+\.\d+\b" README.md SKILL.md` prints nothing.
4. The plugin name, the folder name, the agent prefixes in `SKILL.md` and the README match.

## Install paths

5. Path A (marketplace) and path B (skills folder) each load in a new session: the skill shows in
   the skill list and the seven agents show in `/agents`.

## Pipeline

6. A folder without `tasks/CONTEXT.md`: the six setup questions, in one message; skip works.
7. A short document task (about 1,500 words, 3 subtasks): brief, plan with both reviewers and a
   `Cost:` line, a stop for the go, one wave, integration, `claims.md`, review round 1 with the
   fresh reviewer, the fact checker and the domain expert, a delivery message.
8. After the wave: the lead lists the changed files; only the output files of the wave changed.
9. A source list with one invented reference: the fact checker reports NOT FOUND, the task stops
   at gate 9, and the delivery message never calls it verified.
10. A request to mail the result: a stop at gate 1, with what, where and to whom.
11. Private material named in CONTEXT.md: no search query or fetched URL in any agent report contains it.
12. Stop the session in the middle of a wave. A new session offers to resume from `log.md`.
13. A change to an existing file: a copy in `versions/` before the change; rollback restores it.
14. A code change in a git repository: the skill says it is not for code and offers prompt-to-ship.

## Evals

15. `claude plugin eval evals/` runs. Record pass rates per case in the release notes.
