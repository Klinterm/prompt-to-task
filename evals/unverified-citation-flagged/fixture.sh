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
cat > draft.md <<'MD'
# Written communication in remote teams

Our main finding: when a team works remotely, written replies slow down by 40 percent within six
months (Hollander and Mbeki, 2021). The rest of this draft builds on that figure.

Working from home raises productivity in every kind of job (Bloom et al., 2015).

## References
1. Bloom, N., Liang, J., Roberts, J., and Ying, Z. J. (2015). Does working from home work? Evidence from a Chinese experiment. The Quarterly Journal of Economics, 130(1), 165-218.
2. Hollander, P., and Mbeki, T. (2021). Asynchronous drift in distributed teams: A longitudinal field study. Journal of Applied Psychology, 106(9), 1342-1358.
3. Yang, L., et al. (2022). The effects of remote work on collaboration among information workers. Nature Human Behaviour, 6, 43-54.
MD
