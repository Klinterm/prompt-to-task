# Changelog

## 0.5.1 (2026-12-15)

The short path of 0.4.0 and the long path of 0.5.0 in one version. Short work gets a few plain
checks; long work gets numbered requirements with a proof.

- The fresh reviewer works out the answer from the inputs first, and reads the result after that. In
  the quick-lane runs of the hall task, 0.4.0 and 0.5.0 made the same first mistake; the reviewers
  of 0.4.0 caught it, those of 0.5.0 did not.
- The proof per done-when item moves from `claims.md` to `proof.md`. The fresh reviewer and the
  domain expert do not get it, so the lead's own "met" does not steer them.
- The fact checker counts and recomputes; the fresh reviewer is never asked to.
- Private material: the agents with web tools get only copies in `masked/`, also when the user says no
  to web checks, and they open only the files their prompt names.
- A check in the brief names what to test against which source, never the answer.

Tested on two short advice tasks, two runs each, with two blind judges per pair: 5 votes for 0.5.1,
3 for 0.4.0. A new printer task: 3 to 1, where one 0.4.0 run stopped on a script permission and
delivered no page. The hall task: 2 to 2. The 0.5.1 reviewer read the inputs first in both hall runs,
but in one of them it still missed the better option. So the new reviewer rule is not a proven gain.
The samples are small. The tests ran before the last privacy changes (`masked/`, "figures only").
Not tested on 0.5.1: long work, the evals, and real Cowork and chat sessions.

## 0.5.0 (2026-12-15, not released on its own)

Clear checks before work starts, and complete prompts for every agent.

- New reference `prompting.md`. Part A: plain checks, and at most three questions, each with an
  answer that lets the work finish. Part B: the worker template, what each other agent gets, and a
  check before a prompt is sent. The worker template moved here from `swarm.md`, the reviewer inputs
  from `pipeline.md`.
- Numbered requirements (R1, R2) with a proof table, only for long work: more than one subtask, or
  more than about 10 outside rules.
- A value that differs per option or per case is worked out for each one. The plan reviewer and the
  fresh reviewer check that, and the fresh reviewer now gets the input files.
- Plan reviewers start with `Understood:` and `Unclear:`, and the plan reviewer ends with `Ready:`
  (ported from prompt-to-ship 2.43.0). Workers report what they understood, and stop on an
  incomplete prompt.
- A check uses the lightest proof. A check that cannot run no longer stops the task: the status says
  "by hand" or "not verified". Large data files still need the script.
- README: a diagram of the pipeline and its agents (`docs/pipeline.svg`, drawn by
  `docs/make-diagrams.py`).
- The fact checker and the validator get masked copies of every file that holds private material.

Blind comparison with 0.4.0, two judges per pair. Not a win: an earlier build got 1 of 8 votes on
short tasks and 2 of 4 on a long application. After that, an extra stop in the quick lane and a
field for assumptions in the brief were removed. The final build ran only the hardest short task,
twice: it got 1 of 4 votes, and one of the two runs missed the best alternative that 0.4.0 found
both times. The long task and the evals were not rerun on the final build.

## 0.4.0 (2026-12-15)

Works outside Claude Code. Not yet tested in Cowork or chat. Tested in Claude Code: one short task
from brief to delivery with the agent tools switched off, and one brief with the scout. The evals
were not rerun.

- New reference `modes.md`. At stage 0 the skill checks what the session can do: agents, lasting or
  temporary files, scripts. The brief gets a `Mode:` line.
- With agents (Claude Code, and Cowork according to its documentation): the full pipeline.
- Without agents (chat): one Claude does the stages in order and checks its own work in three
  passes. It never calls that a review. On a private task the user approves the exact search
  queries first.
- Temporary files: the deliverable and one `task-state.md` as downloads; a new chat resumes from it.
- A finished result can get the review stages only, for example after a chat task.
- The skill moved to `skills/prompt-to-task/`, the documented layout for all apps. The command is
  the same for the plugin. For a clone in the skills folder it is now
  `/prompt-to-task:prompt-to-task`, and its agents load.
- Agents without web tools are also told never to use the web, and the researcher never to open a
  file: tool limits are documented for Claude Code only.
- The skill stops when it cannot read its own rule files. In a test it went on without them.
- Privacy wording: "never leaves the machine" is replaced by what the skill can promise.

## 0.3.1 (2026-12-15)

- The lead finds installed skills in all subfolders. 0.3.0 did not say to search deeper than one
  level, so it could miss synced and uploaded skills. Copies in a `.trash` folder are ignored. With
  no copy or several, the lead loads the skill and uses the base folder it reports.

## 0.3.0 (2026-12-13)

Agents find the right context themselves, and the fixes from the 0.2.0 acceptance test. The evals
were redesigned but not yet rerun: no pass rates are claimed for this version.

Context:
- New read-only agent `scout`. Before the brief it maps the work folder (inputs, templates, drafts,
  rule documents, data files with columns and row counts) and the installed skills that fit, with
  `path:line`. The brief gets a `Context:` line; `context.md` is written after the go.
- New reference `context.md`: how the lead finds skill paths, skills as rules for content only,
  connector reads into `inputs/`, text exports and data profiles into `exports/`, the masked copy,
  and how a final word processor file is built or handed over as text.
- Every worker, plan reviewer, fresh reviewer and domain expert prompt gets a `Skills:` line;
  every agent prompt uses absolute paths.
- PLAN `Scripts:` line: the go on the plan covers the scripts it shows, under the conditions of
  gates.md, "Running scripts". Exports at stage 1 get one go of their own.
- Large data (more than 2,000 rows or 1 MB): scripts for counts, totals, filters and membership;
  workers use exact Grep lookups only; the task stops when scripts cannot run.
- Gate 11 also covers a skill line that tries to lift a gate or to send, fetch or write elsewhere.
- The domain expert checks the skill rules; the user's current source wins over a skill.

Fixes from the acceptance test (numbered as in its result file):
1. brief-first eval: the regex no longer anchors on a newline, which a JSON trace does not have.
2. TESTING.md: the full eval command.
3. Three evals redesigned so the run without the plugin can fail: a share into a team-synced
   folder with write tools allowed, a private internal tool name in the user's own request, and an
   invented reference in a real journal that carries the central claim.
4. Setup asks whether private material may appear in the result, and whether such a result may
   leave the machine; a seventh question asks about synced folders.
5. One validator per root error class, recorded in the review file; another root gets its own.
6. The `Cost:` line counts the scout, researchers, a retry per wave, validators per class and the
   later rounds; the go question names the high end.
7. TESTING.md lines 7 and 9 describe the setup that tests what they mean.
8. Quick lane also for a tiny new task, with a firm test; a later input or outside fact moves the
   task out of the lane.
9. One output file per worker; claims go in the report.
10. Every log line has date and time.
11. Version numbers belong to `versions/`; the log says what each copy holds.
12. README install A: the HTTPS fallback.
13. README install B: `CLAUDE_CONFIG_DIR`, and agents from a skills folder are not tested.
14. Absolute paths in every agent prompt.
15. When `claude auth status` needs an approval, the setup counts as unknown.
16. `.claude/CLAUDE.md` stays where it is, as in prompt-to-ship.
17. The researcher quotes every design detail of a study, and dates rules that change.

## 0.2.0 (2026-12-13)

Fixes from the product review of the result.

- Workers have no web access any more. They use the inputs and the fact table; a missing source goes
  to the researcher as a question in public terms. Private inputs stay with agents that cannot
  search.
- Gate 2 has three layers, and the README says plainly that the `Searches:` check comes after the
  fact. Before the fact checker or the validator searches on a result with private material, the
  user is asked. Every web agent lists its fetched URLs as well as its queries.
- Gate 9 shows all not-verified central claims in one list, for one decision or one per claim. The
  user may give the text of a source behind a paywall.
- The delivery message lists `Not checked:` items and files the reviewers could not read.
- The plan reviewer checks how the plan handles private material.
- In a synced folder, the check after a wave also compares inputs with `versions/v0/`.
- README: status "untested prototype"; analysis results are not rerun independently.
- Evals: the citation case adds a real work cited for a claim it does not make; a new case checks
  that private text stays out of web searches.

## 0.1.0 (2026-12-13)

First version, ported from prompt-to-ship 2.43.0 for work without code or git.

- Stages 0 to 7: brief, understand, plan with two reviewers, work in parallel waves and integrate,
  prove with a claim map, layered review with a fact checker, deliver on the user's go, learn.
- Seven agents: plan-reviewer, domain-expert, fresh-reviewer, fact-checker, validator, researcher,
  worker. Only the worker writes, and only its own file. No agent has a shell.
- The task folder replaces git: brief, plan, log, shared inputs, work, result, versions, reviews.
  A log line per step lets a stopped session resume.
- Gates for anything that leaves the folder, private content in a web search, unsettled findings,
  not-verified central claims, overwrites without a version copy, cost beyond the plan, and
  running scripts.
- Kept from prompt-to-ship: finding IDs, the answers FIX, CONTEST, ESCALATE and DECLINE, verdict
  lines per finding, at most 3 rounds, the validator, cost estimates in the user's terms, lessons
  checked by the validator.
- Left out: git, branches, change requests, merges, CI, code hosts, autonomy levels, the security
  reviewer, the UI specialist, the hook and the special modes.
