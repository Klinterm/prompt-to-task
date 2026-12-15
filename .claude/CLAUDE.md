# Working on this repository

This repository is a skill for Claude Code, Cowork and chat that is also a plugin and its own plugin
marketplace. Users install it with `/plugin marketplace add`, by cloning the folder into
`~/.claude/skills/`, or by uploading the zip in the Claude app. This file lives in `.claude/` so it
is not shipped as part of the plugin root.

It is the sister of prompt-to-ship (https://github.com/Klinterm/prompt-to-ship): the same pipeline
for work without code or git. When a rule is shared, check whether prompt-to-ship changed it, and
say in the CHANGELOG which version a port comes from.

## Structure

- `skills/prompt-to-task/SKILL.md`: the orchestrator, in the layout that Claude Code, Cowork and
  chat all load. At most 6,500 bytes; details go in `references/` next to it, each read only
  when the "Read when" table says so. Each rule has one home.
- `.claude-plugin/plugin.json` and `marketplace.json`: the plugin and its marketplace.
- `agents/`: seven read-only agents and one worker that writes only its own output file. No agent
  has a shell.
- `skills/prompt-to-task/references/`: pipeline, prompting, modes, context, swarm, task folder,
  gates, research, learning.
- `docs/pipeline.svg`: the README diagram. When a stage, an agent or a stop changes, edit
  `docs/make-diagrams.py`, run `python docs/make-diagrams.py docs`, and update the alt text.
- `evals/`: behaviour tests in the `claude plugin eval` format. `TESTING.md`: the acceptance test.
  `CHANGELOG.md`: one section per version.

## Rules

- Everything in English. The skill answers users in their own language.
- Generic: no company, product, customer, field, journal or venue names. A user's context belongs
  in their own `tasks/CONTEXT.md`. One exception: eval fixtures may cite real published works as
  test data, next to an invented one that the fact checker must catch.
- `modes.md` is the one home for work without agents. When a reviewer's checks change, look at its
  three self-check passes.
- `prompting.md` is the one home for requirements and for what each agent gets. A new input for an
  agent goes in its table, not in the agent file alone.
- Decide by what a session can do, never by the name of the app.
- No em dashes, en dashes or curly quotes.
- No git, host or code assumption in the pipeline. A script runs only under gates.md, "Running
  scripts".
- When you change behaviour, bump the version in `plugin.json` (semver) and add a CHANGELOG line.
- The plugin name, the folder name, the agent prefixes in `SKILL.md` and the README must match.
- Check with `claude plugin validate .` and the static checks in `TESTING.md` before a release.
