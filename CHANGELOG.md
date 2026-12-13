# Changelog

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
