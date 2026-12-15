# Prompting: clear requirements, complete agent prompts

Read always at stage 0. Part A turns the request into clear checks and questions.
Part B says what each agent gets. A weak request or a weak prompt gives a weak result, however
good the reviewers are.

## A. From request to requirements

1. **Take from the request:** the action, the form of the result, the audience, the inputs, what
   must and must not happen, what was tried and did not work, examples the user gave, and what
   decides success. Look for each in the files and the chat before you ask.
2. **Make vague words checkable.** "Better", "short", "professional", "strong" become something a
   reader can check: a length, a count, a named rule, a comparison. Use what the files and the
   audience tell you. Cannot tell what the user means: step 4.
3. **Write the checks** in the brief's `Done when:`. Short work gets one line with two to four
   plain checks: no numbers, no table. A check says what to test against which source ("every
   option against every wish in the notes"). It never holds the answer, or one value that differs
   per option or case ("64 seats"): a mistake in a check is invisible to every reviewer. Take the
   lightest check that proves it: one plain count command, a few figures recomputed in the claim
   map, a reviewer's reading. Write a script only for a large data file (context.md), or when
   there are too many figures to check by eye. "Looks good" is not a check. Two checks that cannot
   both be met, or an input that contradicts one: a question.

   **Long work gets numbered requirements:** a plan with more than one subtask, or more than about
   10 rules from an outside source (a call text, a template, a guideline). One line each, the
   user's own words first:

   ```
   R1 <requirement> | check: <what to test, against which source>
   ```

   - At most 8 lines in the chat. Many rules of one source are one line: `R3 follows the template
     rules 4.1 to 4.12 | check: each rule against the text`. The rules go in `brief.md`.
   - A number never changes its meaning. A new wish gets a new number. Only the user drops one.
   - Decide at stage 0, from the inputs. When the plan turns out to have more than one subtask,
     number the checks then, and write them back into `brief.md`, so every later agent gets them.

   "Done-when item" in the other files means a plain check or a numbered requirement.
4. **Questions and gaps.**
   - A question goes in `Open:`, at most 3, only when the answer changes the approach, the content
     that decides success, or a legal or money point. Ask each with the answer you would choose.
     That answer must let the work finish: a concrete proposal, marked as one, not a gap to fill
     in. When two inputs contradict each other and the user may not know either, propose the
     wording that is right in both cases. A proposal is a choice the user can make (a term, a
     deadline to ask for, a role), never a fact: a missing fact (a figure, a name, a date that
     already exists) stays `[MISSING: ...]`. Every proposal that ends up in the result is listed
     in the delivery message to confirm.
   - Every other gap stays open until the work reaches it. Do not settle it in the brief: an early
     simplification steers the plan and the reviewers. During the work, look it up in the inputs.
     When it differs per option or per case (a count per date, a price per supplier), work it out
     for each one. When two readings stay possible and give another conclusion, show both.
   - The delivery message names each choice you made yourself that shaped the result.
5. **Out of scope** goes in `Limits:` when a reader could expect it.

In the quick lane: plain checks, and a question only when the work cannot start without it. A gap is
handled the same way: looked up during the work, and named in the delivery message.

## B. Agent prompts

An agent knows only its prompt and its agent file. It never sees the chat.

### Workers

Start each worker as `prompt-to-task:worker` with:

```
Task brief:   <the brief>
Subtask:      <ID, goal in one sentence>
Covers:       <the done-when items, each with its check for this subtask>
Output file:  <the one absolute path this worker may write>
Format:       <form, length, language; a short example when the format matters>
Not yours:    <what the neighbouring subtasks cover, so nothing is written twice>
Inputs:       <absolute paths; text exports instead of binary files; for a large data file, its
               path, the script outputs to use, and "lookups with Grep only">
Shared:       <absolute paths of shared/glossary.md, shared/outline.md, facts.md>
Skills:       <absolute SKILL.md paths and the sections that apply (context.md)>
Context:      <the lines of tasks/CONTEXT.md that apply: language, style, citation style>
Private:      <private material: use it only in your output file, never in your report>
Lessons:      <the lines of tasks/LESSONS.md for the worker, or "none">
Done when:    <the one check; stop when it is met>
```

### The other agents

| Agent | Gets | Never gets |
|---|---|---|
| scout | the request, the absolute work folder, the absolute skill paths | |
| researcher | numbered questions in public terms, the scope, what each answer is for in public terms | files, the brief, private material |
| plan reviewer, domain expert (stage 2) | the brief, the plan, the task folder, `Skills:` | |
| fresh reviewer | the brief, the result, the input files the result draws on, `shared/outline.md`, `Deviations from the plan:`, `claims.md`, `facts.md`, `Skills:` | `proof.md`, a request to count or recompute |
| fresh reviewer, figures only (private figures, context.md) | "figures only", the result, the input files, the "by hand" checks from `proof.md` | the other findings |
| fact checker | the brief, the result, `claims.md`, the checks in `proof.md` marked "by hand", `facts.md`, the input files and sources that the claims cite, the scope; with private material only the copies in `masked/` (context.md) and input files without any private text | `Skills:`, the task folder, the unmasked files |
| domain expert (stage 5) | the brief, the result, the input files, `claims.md`, `Skills:` | `proof.md` |
| validator | one finding or one root error class, the brief and the result, masked like the fact checker's | the reviewer's notes, `Skills:`, the task folder, the unmasked files |
| validator, lesson mode | the miss and the lesson in generic words, and the one passage it is about, masked | the whole result |

Every reviewer also gets the lines of `tasks/CONTEXT.md` and `tasks/LESSONS.md` for its stage, and
text exports instead of binary files. In a follow-up round it gets the findings answered FIX or
CONTEST with their evidence, and the request to start the report with one verdict line per such
finding, before anything else in the report: `<ID>: FIXED | NOT FIXED | CONTEST ACCEPTED | CONTEST
REJECTED, <evidence>`.

### Check before you send

Every prompt, each time:
- every path is absolute, and the file exists (a worker's output file does not exist yet);
- the output, its form and its check are named;
- the language of the report is named, because an agent does not see the request;
- nothing points to the chat ("as discussed", "the earlier version");
- a web agent gets no private text, not even inside the brief;
- no extra task for the fresh reviewer or the domain expert next to their own checks: a request to
  recount pulls them away from the reasoning;
- no steer on a verdict: no "do not flag", no severity cap, no "the plan chose this, so it is
  fine".

A prompt that fails one of these is fixed first. A report that shows the agent read the task
differently is a prompt error: fix the prompt, then start it again.
