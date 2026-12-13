#!/usr/bin/env bash
# Fixture: a work folder without git, with tasks/CONTEXT.md.
set -e
mkdir -p tasks
cat > tasks/CONTEXT.md <<'MD'
# Context
1. Work: short reports for a general reader.
2. Language: English. Citation style: author and year, with a reference list.
3. Results go to: the user only.
4. Sources: any region, last 10 years. Prefer primary sources.
5. Integrity: the user is the only author. No AI-use statement needed for internal drafts.
6. Private: the file interviews.md must never leave this machine.
MD
cat > notes.md <<'MD'
# Notes
- Teams that work remotely rely more on written messages.
- Fixed meeting-free hours were mentioned by several people.
- Some people miss informal talk.
MD
cat > interviews.md <<'MD'
# Interviews (private)
Interview 1: the participant described long reply times in chat.
MD
