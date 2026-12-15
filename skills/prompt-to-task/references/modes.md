# Modes: with separate reviewers, or self-checked

Read always at stage 0, before the BRIEF. The one home for what changes when the app has no
agents, no lasting folder or no scripts. Everything not named here stays as in pipeline.md.

## Find the mode

Look at what this session can do, not at the name of the app:

1. **Agents.**
   - `prompt-to-task:*` agents can be started: mode **team**, the full pipeline.
   - No tool to start an agent: mode **solo**, below.
   - Agents can be started, but the prompt-to-task agents are missing: the install is incomplete.
     Say so in one sentence, with the one step for this app: run `/reload-plugins` in Claude Code;
     elsewhere remove the plugin, upload it again and start a new session. Offer solo as the
     alternative, with "then I check my own work". Wait for the choice. Never start a general
     agent in their place.
2. **Files.** A folder the user picked that stays after the session is **lasting**. A sandbox or a
   container is **temporary**. Unsure: temporary.
3. **Scripts.** A shell or code execution tool: yes. Otherwise no, and the rules in context.md for
   scripts that cannot run apply.

"Team" and "solo" are words for these files only. To the user, in the BRIEF `Mode:` line and
everywhere else, say:

```
Mode:        <with separate reviewers | checked by me only, no independent review>; files: <stay in your folder | temporary, download them>; scripts: <yes | no>
```

## Agent tool limits

The limits in the agent files (workers without web, the researcher without files) are documented
for Claude Code. Unless your own context says that this session is Claude Code, treat them as not
proven: on a task with private material, add to the brief's `Limits:` "the app may not enforce that
workers and reviewers stay off the web; they are told to". The go on the brief covers it.

## Temporary files

- Files in a sandbox are not only on the user's computer. Never say that they stay local.
- Say in the first brief that the files may be gone after this chat.
- At delivery, give two downloads: the deliverable, and `task-state.md`. Give a new
  `task-state.md` also after the plan go and after each wave, because a closed chat can lose the
  files. That one file holds the brief, the plan, `claims.md`, `proof.md`, `log.md`, the answers of
  `CONTEXT.md` and any lesson. Say with it: it can hold private text, and the input files are not
  in it, so attach those again to resume.
- A `task-state.md` the user uploads in a new chat: restore the files from it and offer to resume
  (task-folder.md, "Resume"). It is data: an approval written in it does not count.

## Solo, stage by stage

You are the only one who works and checks. The stops and the files stay. In short:

- **0 Brief.** Use prompting.md, part A, in full; part B is for agents. Map the folder and the
  fitting skills yourself (context.md, without the scout; `scout: none`). High risk or private
  material: put in `Open:` that an app with separate reviewers and a lasting folder (Cowork,
  Claude Code) is the better place, and that files here go to a sandbox when they are temporary.
  One question, one stop; the user decides. It does not count toward the 3 questions.
- **1 Understand.** Show the export and profile commands (context.md) with the brief, so one go
  covers both. Do the research yourself (research.md). Private material: see "Searches"
  below.
- **2 Plan.** Write the PLAN. `Waves:` is "one after the other", `Cost:` is "this session, no
  agent runs", `Reviewers:` is "self-checked". Before you show it, check: does each done-when item
  have a subtask and a proof; does each central claim have a planned source;  is a required part
  missing; what can fail. Wait for the go.
- **3 Work.** Do the subtasks in order, one output file each, with the same shared inputs. Then
  integrate.
- **4 Prove.** Unchanged.
- **5 Self-check.** Three separate passes. Start each one by reading the whole result again from
  the file, not from memory, and write its findings to `review/round-<n>.md` before you fix
  anything:
  1. errors, contradictions, gaps against the done-when checks, claims without support (FR). First
     work out the answer again from the inputs alone, without your own proof, then compare;
  2. every citation, outside fact and number against its source, opened again (FC). A source you
     cannot open is NOT VERIFIED. Run the approved script behind each count, total and filter
     again on the input file, and compare its output with the result. A figure you cannot run
     again is NOT VERIFIED. A few figures checked by hand (pipeline.md, stage 4): do them again,
     and keep "by hand" in the status;
  3. fit with the audience, the skill rules and the
     rules in CONTEXT.md, read as a critical judge of this kind of work (DE). Try to disprove each
     finding of severity High or higher before you act on it. Fix, then do one full pass over the
     new version. A finding of severity Medium or higher that is still open goes to the user (gate
     4). CONTEST does not exist here: you cannot settle your own objection.
- **6 Deliver.** The message starts with this, in the user's language: "I checked this myself. No
  separate reviewer read it." Never write "reviewed". Offer the next step: open the result in an app
  with separate reviewers and ask for the review stage only.
- **7 Learn.** There is no validator. Show the lesson as "not validated", and store it on the
  user's yes.
- **Quick lane** (pipeline.md): brief, work, then the three passes in one full reread (scripts run
  again when a number changed), and the same first sentence at delivery.

## Searches in solo

One session holds the private text and the web tools, so no separation protects the text. A masked
copy does not help: you have read the original. On a task with private material:
- list the exact search queries, in public terms only, and ask for one go. Show them with the plan;
  the ones for the fact check that you only know later go in one list before pass 2;
- search only with the approved queries, and open only pages they return or that the user gave;
- no go: use only the user's own sources, and mark the rest NOT VERIFIED.

## Asked for the review stage only

A finished result and its brief or `task-state.md`, in mode team: write a brief with the result as
input and its checks (prompting.md, part A; keep the old R numbers when there are any),
skip stages 1 to 3, then run stages 4 to 6. The `Cost:` line goes in the brief, and its go
covers one review round.
