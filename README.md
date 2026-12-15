# prompt-to-task

From prompt to finished task, for work without code or git: a scientific paper, a report, a
literature review, an analysis, a proposal, a plan.

You give Claude a task. prompt-to-task does not just start writing. It writes a brief, makes a
plan that two reviewers check, splits the work over parallel workers, merges their parts into one
result, proves each requirement with evidence, and has the result checked by fresh reviewers and a
fact checker. Nothing is sent, shared or published without your word.

Status: untested prototype. An acceptance test of an early version passed 13 of 15 lines on a short
report in Claude Code. The context scout, Cowork, chat and the two real-task lines in `TESTING.md`
have not run yet. Feedback is welcome (see "Problems and ideas").

## Where it works

| | Claude Code | Cowork | Chat |
|---|---|---|---|
| Who checks the work | separate reviewers | separate reviewers | Claude checks its own work |
| Parallel workers | yes | yes | no, one after the other |
| Your files | your folder | the folder you pick | a temporary sandbox: download them |
| Tested | an early version | not yet | not yet |

The skill looks at what the session can do and says it in the `Mode:` line of the brief. Chat does
not load the agents of a plugin, so there is no independent review there. The delivery message says
so. For confidential work, or work that you submit, use Cowork or Claude Code.

prompt-to-task is the sister of [prompt-to-ship](https://github.com/Klinterm/prompt-to-ship), which
does the same for code changes in a git repository. The ideas are the same. The git parts are gone.

## Why

A single agent that writes a long document in one go makes the same mistakes again and again:

- it answers a nearby, easier question;
- it invents a reference, or cites a real one for a claim it does not make;
- parallel parts drift apart in terms, numbers and tone;
- it reviews its own work, so it does not see its own blind spots;
- it says "done" without proof.

prompt-to-task puts a fixed process around the work so that each of these gets caught by someone
who did not make it.

## How it works

<p align="center">
  <img src="docs/pipeline.svg" width="760" alt="The pipeline. You give a task. A scout maps your folder and the skills that fit. Stage 0: brief, waits for you on high risk or an open question. Stage 1: understand, with a researcher only for outside facts, who never sees your files. Stage 2: plan, checked by the plan reviewer and the domain expert. The plan with the verdicts always waits for your go. Stage 3: work in waves of at most 5 parallel workers, who each write only their own file. The lead checks each wave, starts the next one, and merges the parts after the last one. Stage 4: prove. Stage 5: review by a fresh reviewer, a fact checker when there are facts or numbers, and a domain expert. A validator tries to disprove each serious finding. The lead answers every finding, and a next round follows when needed, at most 3. Stage 6: deliver, and your word each time to send, share or submit. Stage 7: learn.">
</p>

The diagram shows a full task with separate agents. A small task takes the quick lane: no scout, no
plan review, and no extra stop when nothing is unclear. In chat, Claude does all these steps itself,
in separate passes.

| Stage | What happens | Who |
|---|---|---|
| 0. Brief | A scout maps your folder and the installed skills that fit. Then goal, audience, deliverable, context, limits, done-when checks, risk. You confirm on high risk or an open question. | the scout, the lead |
| 1. Understand | Copy the files you pick from connected services, make text exports of Word, PDF and spreadsheet files, profile large data files. Find outside facts and sources. | the lead, the researcher |
| 2. Plan | Split the work into subtasks and waves, with a cost estimate. Two reviewers check it. You give the go. | plan reviewer, domain expert |
| 3. Work | Workers write their subtasks in parallel waves. The lead checks each wave and merges the parts. | workers, the lead |
| 4. Prove | Evidence for each done-when check. A map from each claim to its source. | the lead |
| 5. Review | Fresh reviewer, fact checker and domain expert in parallel. A validator tries to disprove every serious finding. At most 3 rounds. | four reviewers |
| 6. Deliver | The result, what was checked, and what is still not verified. Anything outside the task folder waits for your go. | the lead |
| 7. Learn | A miss becomes a lesson for the next task. | the lead, the validator |

The "lead" is the main Claude session. It owns the result and starts every agent.

## A clear request first

A vague request gives a vague result. So before any work starts:

1. **Clear checks.** Your request becomes a few checks that a reader can do. Long work, or work with
   many outside rules, gets a numbered list: R1, R2, R3. Each one has a check and a proof.
2. **At most three questions.** Claude looks in your files first. Each question comes with a
   proposed answer. The delivery message names every choice that Claude made itself.
3. **Nothing drops out.** The plan links every check to a subtask and a proof. The delivery message
   names each one that is not met or not verified.
4. **Complete agent prompts.** An agent never sees your chat. Each prompt follows a fixed template
   and is checked before it is sent. The two plan reviewers first say what they understood. A
   different reading is fixed before any work starts.

## Finding the right context

Most bad results come from missing context, not from bad writing. So before the brief:

1. **The scout** looks through your work folder: inputs, templates, earlier drafts, rule documents,
   and data files with their columns and row counts.
2. **Your installed skills.** The lead picks the skills that fit the request, for example a skill
   with the rules of a funding call or of a game format. The scout reads them and lists each rule
   that applies, with its place in the skill.
3. **Connected services.** The lead names the services that may hold inputs (cloud files, mail)
   and asks which files to use. It only reads; sending or sharing always waits for your go.
4. **One index.** The brief shows a `Context:` line. After your go, the index goes to `context.md`.
   Every worker, the plan reviewer, the fresh reviewer and the domain expert then get the paths
   of the skill sections that apply and read them themselves.

A skill sets rules for content and structure. It never lifts a safety stop. When your current
source (a call text, a template) differs from a skill, you are asked which one counts.

**Word, PDF and spreadsheets.** Agents read text. The lead makes text exports, and makes them again
after every change. When the result must be a Word file, the lead builds it from the reviewed text
with an installed document skill or a script, and says what was and was not checked (layout, page
limits). If that is not possible, you get the text to paste into the template.

**Large data.** A data file with more than 2,000 rows or more than 1 MB is never read whole. Counts,
totals, filters and "do I have this" checks are done by scripts that the plan lists. You approve
them with the plan. If scripts cannot run, the task stops instead of guessing.

## The swarm

Parallel workers are fast, but they drift apart. prompt-to-task keeps them in line:

1. **Shared inputs first.** Before any worker starts, the lead writes a glossary, an outline with
   section numbers and a fact table. Every worker gets the same three files.
2. **One file per worker.** Each worker writes only its own output file. After each wave the lead
   checks which files changed. A worker that wrote anywhere else has its work discarded.
3. **Waves.** Only independent subtasks run together, at most 5 at a time. A subtask that needs
   another one's result waits for the next wave.
4. **One integration.** The lead merges the parts into one voice, one numbering and one set of
   terms.
5. **No self-review.** Workers never review. Review is done by fresh agents that never wrote any
   part and never see the chat.

## The agents

| Agent | Role | Can write? |
|---|---|---|
| `prompt-to-task:scout` | Maps your folder and the fitting skills before the brief: inputs, templates, drafts, data, rules. | no |
| `prompt-to-task:plan-reviewer` | Checks the plan: structure, method, split, evidence, cost. | no |
| `prompt-to-task:domain-expert` | Checks fit with goal, audience and field. Reads as a demanding peer reviewer. | no |
| `prompt-to-task:fresh-reviewer` | Works out the answer from your files first, then reads the result. Finds errors, gaps, contradictions, unsupported claims. | no |
| `prompt-to-task:fact-checker` | Checks every citation, fact and number against its source. | no |
| `prompt-to-task:validator` | Tries to disprove each serious finding, and each new lesson. | no |
| `prompt-to-task:researcher` | Finds outside facts and sources on the web. Gets only questions, never your files. | no |
| `prompt-to-task:worker` | Writes one subtask to one file, from your inputs and the fact table. No web access. | its own file only |

Among the agents, only workers write, each in its own file. The lead (the main session) writes
the brief, plan, log, claim map and the merged result. No agent has a shell.

## Citations and facts

Invented or misused references are the biggest risk in research writing. So:

- The researcher and the workers never build a reference from memory. A gap stays visible as
  `[MISSING: ...]`.
- The fact checker finds each cited work itself, checks the details, and reads the source to see
  if it supports the claim. A claim that goes further than its source is marked OVERSTATED.
- Anything it cannot confirm is NOT VERIFIED. It is never counted as fine.
- A claim the result relies on that is not verified stops the task. You get one list and decide
  once or per claim: remove it, weaken it, or keep it with a mark. For a source behind a paywall,
  you can give the text and the fact checker checks it.
- The delivery message lists every claim that is still not verified.

## Your data stays yours

- Claude itself reads the files you give it, as in any session. This section is about what goes
  further than that.
- In chat, your files go to a sandbox that belongs to the chat. They do not stay only on your
  computer.
- You name private material once, in `tasks/CONTEXT.md` or in the brief.
- Workers read your files but have no web access. The researcher searches the web but never sees
  your files: it gets only questions in public terms.
- The fact checker and the validator can search the web. With private material they get only masked
  copies: neutral labels replace names and figures. You are asked first whether they may search.
  That they open only those copies is an instruction, not a technical lock.
- Every agent with web access lists its queries and the pages it opened. The lead checks them after
  each run. This is a check after the fact, not a filter: a query that broke the rule has already
  gone out, and you are told at once.
- The tool limits of the agents, such as "workers have no web", are documented for Claude Code.
  For Cowork we found no documentation. There the agents are told to stay off the web, but the app
  may not enforce it.
- In chat there are no separate agents. On a private task you approve the exact search queries
  first.
- Nothing is sent, shared, uploaded, submitted or published without your explicit go for that one
  action.
- `tasks/CONTEXT.md` and `tasks/LESSONS.md` stay in your work folder. Whether they go into a shared folder
  is your choice.
- Authorship, how you disclose the use of AI tools, and originality rules are yours to decide. You
  write them in `CONTEXT.md`; the reviewers check that the result follows them.

## The task folder

Without git, the history lives in a folder next to your work:

```
tasks/
  CONTEXT.md            audience, language, style, citation style, venue rules, private material
  LESSONS.md            lessons from earlier tasks
  2026-12-13-literature-review/
    brief.md  context.md  plan.md  log.md  facts.md  claims.md  proof.md
    inputs/   exports/   scripts/   shared/   work/   result/   versions/   review/   masked/
```

- `versions/` holds a copy before every change, so you can always go back.
- `log.md` records each step. When a session stops in the middle, the next one offers to resume.
- `review/` holds every reviewer report and the answer to each finding.

Add `tasks/` to a `.gitignore` if your work folder is a repository and you want to keep it out.

## Install

**A. Claude Code, as a plugin**

1. In Claude Code, run `/plugin marketplace add Klinterm/prompt-to-task`. Without an SSH key for
   GitHub, recent versions of Claude Code fall back to HTTPS by themselves. If the step still fails,
   set the environment variable `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`, as the
   [Claude Code plugin documentation](https://code.claude.com/docs/en/plugins/host-marketplace)
   says, and start a new terminal.
2. Run `/plugin install prompt-to-task@prompt-to-task`.
3. Start a new session. The command is `/prompt-to-task:prompt-to-task`.

**B. Claude Code, as a skills folder**

1. Clone the repository into your skills folder:

   ```bash
   git clone https://github.com/Klinterm/prompt-to-task ~/.claude/skills/prompt-to-task
   ```

   On Windows the folder is `%USERPROFILE%\.claude\skills\prompt-to-task`. When the environment
   variable `CLAUDE_CONFIG_DIR` is set, the skills folder is `skills` inside that folder instead.
2. Start a new session. The command is `/prompt-to-task:prompt-to-task`. The agents load with it:
   check `/agents`.

**C. Cowork and chat, as an upload**

1. Download the repository as a zip: on GitHub, **Code**, then **Download ZIP**.
2. In the Claude app, open the plugins page and choose **Add**, then **Upload plugin**.
3. In Cowork, pick the folder where your work lives. In chat, attach your files.
4. Ask for your task and name prompt-to-task, or type `/` and pick it.

An uploaded copy does not follow GitHub. For a new version, upload the new zip.

## Use

1. Open Claude Code or Cowork in the folder where your work lives, or attach your files in a chat.
2. Run the command with your task, for example:

   ```
   /prompt-to-task:prompt-to-task Write a 4,000-word literature review on <topic>
   for <audience>, based on the papers in ./sources. Citation style from CONTEXT.md.
   ```

3. The first time, it asks seven short questions and writes `tasks/CONTEXT.md`. You can skip them.
4. Confirm the brief. Confirm the plan and its cost estimate.
5. Read the delivery message: where the result is, what was checked, and what is still open.

For a small change to an existing result (one paragraph, one table), it uses a quick lane: a brief,
the change and a short review, without a plan review.

**Analysis scripts.** Workers have no shell. When a result depends on an analysis, the lead shows
the exact command and runs it only after your go. Its output goes to a file in the task folder, so
every number can be traced and rerun. No agent reruns the analysis independently: the fact checker
recomputes only what it can from the numbers in the result, and the domain expert reads the method.
Check analysis results yourself.

**With prompt-to-ship.** Both plugins can be installed together. A code change in a git
repository belongs to prompt-to-ship; prompt-to-task says so and offers it.

## Cost

A task uses more agent runs than a single chat. A typical document task runs:

- 1 scout run before the brief;
- 2 plan reviews;
- one worker per subtask, often 3 to 8;
- 3 reviewers per review round, plus a validator per serious finding, for 1 to 3 rounds.

The plan always shows the estimate in its `Cost:` line, and nothing runs until you say go. On a
subscription plan the estimate is in agent runs and tokens; with API billing it also gives a price.

The swarm here is a set of separate workers that each write one file. It is not the experimental
agent teams feature, where agents message each other.

## Requirements

Claude Code, Cowork or chat with plugin support. Web search for the researcher and the fact checker; without it,
every outside fact is reported as not found.

## Problems and ideas

Open an issue at https://github.com/Klinterm/prompt-to-task/issues.

## Contents

| Path | What |
|---|---|
| `skills/prompt-to-task/SKILL.md` | The orchestrator: brief, stages, standing rules. |
| `references/pipeline.md` (all references are in `skills/prompt-to-task/`) | Stages 0 to 7, reviewers, findings, rounds, cost. |
| `references/swarm.md` | Subtasks, waves, worker prompt, checks after each wave, integration. |
| `references/task-folder.md` | Layout, setup, versions, log, resume. |
| `references/gates.md` | Risk levels and the gates that always stop. |
| `references/research.md` | Outside facts and the fact table. |
| `references/prompting.md` | Checks, questions, agent prompts. |
| `references/modes.md` | What changes without agents, a lasting folder or scripts. |
| `references/context.md` | Scout, skills, connectors, text exports, large data. |
| `references/learning.md` | Lessons from misses. |
| `agents/` | The eight agents. |
| `docs/` | The diagram above, and the script that draws it. |
| `evals/` | Behaviour tests. |
| `TESTING.md` | The acceptance test before a release. |

## Credits

Some ideas for clear requests and prompts come from
[prompt-master](https://github.com/nidhinjs/prompt-master) (MIT). The text here is our own.

## License

MIT. See `LICENSE`.
