# Changelog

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
