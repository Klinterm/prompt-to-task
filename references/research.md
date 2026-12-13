# Outside facts and sources

Read when the task needs a fact, figure, rule or published work that the user's inputs cannot
prove.

1. **Questions.** Write numbered questions in public terms only: no private content, no
   unpublished data, no client or personal names (gate 2). Each question names its region and
   period when they matter.
2. **Scope.** From CONTEXT.md, question 4, and the brief: region, period, preferred and excluded
   sources. Missing scope for a question that needs it: ask the user.
3. **Researcher.** Start `prompt-to-task:researcher` with the questions and the scope. More than
   10 questions: split them over at most 3 researchers in parallel, and count them in `Cost:`.
4. **Fact table.** Write the answers to `facts.md`, one row per fact or source, with an ID
   (`F1`, `F2`, ...), the value or claim, region and period, the source with URL or DOI, the date
   read, and the confidence. Conflicts, not-found items and out-of-scope values go in lists below
   the table. Never fill a gap from memory.
5. **Use.** Workers cite fact IDs. A claim that needs a source and has none stays `[MISSING: ...]`
   until a source is found or the user decides (gate 9).
6. **Check.** The fact checker checks the result, not the table alone: it finds the sources itself
   (stage 5b).

Rules, lists and statuses that change over time carry two dates in `facts.md`: the date the source
states and the date it was read. An installed skill's rule wins over a web result, unless the
user's current source says otherwise; a difference is a question to the user.

The user's own sources (a reference list, a folder of papers) count as inputs. Add them to
`facts.md` with the type `user`; the fact checker still checks that they support the claim.
