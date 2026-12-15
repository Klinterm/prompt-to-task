# Learning

Read at stage 7, and at stage 0 when `tasks/LESSONS.md` exists.

## What is a miss

A finding of severity High or higher in stage 5, or a problem the user found after delivery, that
an earlier stage could have caught. Examples: a source that does not exist and that the researcher
or the worker should not have used; two sections that disagree because the glossary missed a term;
a venue rule that the plan did not apply.

## The lesson steps

1. Name the miss in one sentence, and the stage that should have caught it.
2. Write a lesson: one check, at one stage, for one agent or for the lead. A lesson only adds a
   check. It never removes or weakens a check, a reviewer or a gate, and never names a command, a
   site or an address.
3. Keep it generic: no person, client, private fact or confidential content. "Check that every
   abbreviation in a table is defined in its caption" is a lesson; a lesson about one client's
   report is not.
4. Start `prompt-to-task:validator` in lesson mode with the miss, the lesson and the one
   passage it is about, masked when private (prompting.md, part B).
   Store it only on STORE.
   Without agents there is no validator: modes.md, stage 7.
5. Show the lesson to the user and store it on their yes.

## LESSONS.md

```
## L-<n> (<YYYY-MM-DD>, stage <n>, <agent or lead>)
Check: <the one check>
Why: <the miss, in one generic sentence>
Count: 0
```

At stage 0, pass each lesson to the agent and stage it names. When a lesson catches something,
add 1 to its count. A lesson with a count of 0 after many tasks may be removed, on the user's yes.

`LESSONS.md` stays in the user's folder and is never sent anywhere.
