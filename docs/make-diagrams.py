"""Generate the README diagram of prompt-to-task as a static SVG file.

Run: python docs/make-diagrams.py docs
"""
import sys
from html import escape

OUT = sys.argv[1]
FONT = "Segoe UI, -apple-system, Helvetica, Arial, sans-serif"
BG, LINE, NOTE = "#1b1b1a", "#8f8e89", "#d6d5cf"
STYLE = {  # fill, stroke, title, subtitle
    "main":  ("#3c3489", "#5b52c4", "#ffffff", "#d6d3f5"),
    "agent": ("#0f5c45", "#2a8a69", "#ffffff", "#bfe8d8"),
    "wait":  ("#7a2e14", "#b04a26", "#ffffff", "#f6d2c2"),
    "start": ("#3f3f3c", "#64635e", "#ffffff", "#d6d5cf"),
}
W = 960
SX, SW = 55, 420            # spine column
SIDEX, SIDEW = 535, 355     # side column
LOOPX = 938                 # the two loops run here
H, GAP, FAN = 66, 36, 52
SC = SX + SW / 2
BODY = []


def box(x, y, w, kind, title, sub):
    fill, stroke, tc, sc = STYLE[kind]
    cx = x + w / 2
    BODY.append(
        f'<rect x="{x}" y="{y}" width="{w}" height="{H}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
        f'<text x="{cx}" y="{y + H / 2 - 4}" text-anchor="middle" font-size="17" font-weight="600" fill="{tc}">{escape(title)}</text>'
        f'<text x="{cx}" y="{y + H / 2 + 18}" text-anchor="middle" font-size="14" fill="{sc}">{escape(sub)}</text>')


def path(points, head=False, both=False, dash=False):
    d = "M" + " L".join(f"{x},{y}" for x, y in points)
    extra = ' marker-end="url(#a)"' if head or both else ""
    extra += ' marker-start="url(#a)"' if both else ""
    extra += ' stroke-dasharray="5 5"' if dash else ""
    BODY.append(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="1.5"{extra}/>')


# spine: (kind, title, sub, side box or None, options)
# fan:   list of agents that run in parallel
rows = [
    ("spine", "start", "You give a task", "A paper, a report, an analysis, a plan", None, {}),
    ("spine", "agent", "Scout", "Maps your folder and the skills that fit", None, {}),
    ("spine", "main", "Stage 0: brief", "Goal, audience, checks, questions",
     ("wait", "Waits for you", "On high risk or an open question"), {}),
    ("spine", "main", "Stage 1: understand", "Your files, sources and data",
     ("agent", "Researcher", "Only for outside facts; never sees your files"), {}),
    ("spine", "main", "Stage 2: plan", "Subtasks, waves, evidence, cost", None, {}),
    ("fan", [("Plan reviewer", "Structure, split, evidence"), ("Domain expert", "Goal, audience, field")]),
    ("spine", "main", "Plan with the verdicts", "With the number of agent runs",
     ("wait", "Waits for your go", "Always"), {}),
    ("spine", "main", "Stage 3: work in waves", "Same glossary, outline and facts for all", None, {"loop_end": "wave"}),
    ("fan", [("Worker", "Writes only its own file"), ("Worker", "Writes only its own file"),
             ("Worker", "At most 5 in one wave")]),
    ("spine", "main", "Check the wave", "After the last wave: merge the parts", None, {"loop_start": ("wave", "Next wave")}),
    ("spine", "main", "Stage 4: prove", "Evidence per check, a source per claim", None, {}),
    ("spine", "main", "Stage 5: review", "Nobody reviews their own work", None, {"loop_end": "round"}),
    ("fan", [("Fresh reviewer", "Fresh eyes, never sees the chat"), ("Fact checker", "When there are facts or numbers"),
             ("Domain expert", "Reads as a critical judge")]),
    ("spine", "agent", "Validator", "Tries to disprove each serious finding", None, {}),
    ("spine", "main", "Answer every finding", "Fix it, or contest it with evidence", None,
     {"loop_start": ("round", "Next round, at most 3")}),
    ("spine", "main", "Stage 6: deliver", "The result, and what is not verified",
     ("wait", "Your word, each time", "To send, share or submit"), {}),
    ("spine", "main", "Stage 7: learn", "A miss becomes a lesson for the next task", None, {}),
]
FANS = {2: (300, [70, 490]), 3: (270, [35, 335, 635])}

y, loop_y = 28, {}
for i, row in enumerate(rows):
    nxt = rows[i + 1][0] if i + 1 < len(rows) else None
    if row[0] == "spine":
        _, kind, title, sub, side, opt = row
        mid = y + H / 2
        box(SX, y, SW, kind, title, sub)
        if side and side[0] == "agent":
            path([(SX + SW + 4, mid), (SIDEX - 4, mid)], both=True)
            box(SIDEX, y, SIDEW, *side)
        elif side:
            path([(SX + SW, mid), (SIDEX, mid)], dash=True)
            box(SIDEX, y, SIDEW, *side)
        if "loop_end" in opt:
            loop_y[opt["loop_end"]] = mid
        if "loop_start" in opt:
            name, label = opt["loop_start"]
            path([(SX + SW, mid), (LOOPX, mid), (LOOPX, loop_y[name]), (SX + SW + 3, loop_y[name])], head=True)
            BODY.append(f'<text x="{SX + SW + 18}" y="{mid - 9}" font-size="14" fill="{NOTE}">{label}</text>')
        y += H
        if nxt == "spine":
            path([(SC, y), (SC, y + GAP - 2)], head=True)
            y += GAP
        elif nxt == "fan":
            path([(SC, y), (SC, y + 18)])
            y += FAN
    else:
        bw, xs = FANS[len(row[1])]
        centers = [x + bw / 2 for x in xs]
        bus = y - FAN + 18
        path([(centers[0], bus), (centers[-1], bus)])
        for x, c, (title, sub) in zip(xs, centers, row[1]):
            path([(c, bus), (c, y - 2)], head=True)
            box(x, y, bw, "agent", title, sub)
            path([(c, y + H), (c, y + H + 18)])
        bus = y + H + 18
        path([(centers[0], bus), (centers[-1], bus)])
        path([(SC, bus), (SC, y + H + FAN - 2)], head=True)
        y += H + FAN

y += 40
lx = SX
for kind, label in [("main", "Lead (main session)"), ("agent", "Separate agent"), ("wait", "Waits for you"), ("start", "Start")]:
    fill, stroke, _, _ = STYLE[kind]
    BODY.append(f'<rect x="{lx}" y="{y - 13}" width="18" height="18" rx="4" fill="{fill}" stroke="{stroke}"/>'
                f'<text x="{lx + 28}" y="{y + 1}" font-size="15" fill="{NOTE}">{label}</text>')
    lx += 28 + len(label) * 8.2 + 40
y += 32

LABEL = ("The prompt-to-task pipeline: scout and brief, understand, plan with two reviewers, work in waves of "
         "parallel workers, prove, review with three reviewers and a validator, deliver, learn.")
with open(f"{OUT}/pipeline.svg", "w", encoding="utf-8", newline="\n") as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{int(y)}" viewBox="0 0 {W} {int(y)}" '
            f'role="img" aria-label="{escape(LABEL)}" font-family="{FONT}">'
            f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,1 L9,5 L0,9" fill="none" stroke="{LINE}" stroke-width="1.6"/></marker></defs>'
            f'<rect width="{W}" height="{int(y)}" rx="14" fill="{BG}"/>' + "".join(BODY) + "</svg>\n")
print("ok", W, int(y))
