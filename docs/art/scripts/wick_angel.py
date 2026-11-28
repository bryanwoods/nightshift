"""Draws Angel Wick from Wick's town sheet and his happy portrait: white robes, small feathered
wings, a golden staff and a halo. Run from the repo root: python3 docs/art/scripts/wick_angel.py"""
import re
from pathlib import Path

ROBE = {"d": "m", "n": "u", "s": "x"}


def angel(rows, facing):
    g = [list(r) for r in rows]
    for y in range(6, 31):
        for x in range(16):
            if g[y][x] in ROBE and not (x >= 12 and facing != "up"):
                g[y][x] = ROBE[g[y][x]]
            elif g[y][x] == "d" and x >= 12:
                g[y][x] = "o"
    for x in range(5, 11):
        g[0][x] = "l"
    g[1][4] = "l"; g[1][11] = "l"
    for y, (x0, x1) in enumerate(((1, 2), (0, 2), (0, 2), (0, 1), (1, 2), (0, 2), (1, 1)), start=9):
        for x in range(x0, x1 + 1):
            if g[y][x] == ".":
                g[y][x] = "x" if (x + y) % 3 else "u"
        if g[y][x0 - 1 if x0 > 0 else 0] == "." and x0 > 0:
            g[y][x0 - 1] = "k"
    return ["".join(r) for r in g]


def frames(text):
    out, name, rows = [], None, []
    for line in text.splitlines():
        m = re.match(r"@(\w+)(.*)", line)
        if m:
            if name and rows:
                out.append((name, rows, ""))
            name, rows = m.group(1), []
            if m.group(2).strip():
                out.append((name, None, m.group(2)))
                name = None
        elif name is not None and line.strip() and not line.startswith("#"):
            rows.append(line)
    if name and rows:
        out.append((name, rows, ""))
    return out


src = Path("assets/px/sprites/wick.txt").read_text()
body = []
for name, rows, alias in frames(src):
    if rows is None:
        body.append(f"@{name}{alias}")
    else:
        body.append(f"@{name}\n" + "\n".join(angel(rows, name.split('_')[0])) + "\n")
Path("assets/px/sprites/wick_angel.txt").write_text(
    "# wick_angel 16x32\n# Angel Wick: white robes, small feathered wings, a golden staff and a halo. Drawn by docs/art/scripts/wick_angel.py from wick.txt.\n# rules: viewpoint, outline, characters\n\n" + "\n".join(body) + "\n")

pt = Path("assets/px/portraits/wick.txt")
text = pt.read_text()
text = re.split(r"\n(?=@angel\b)", text)[0].rstrip("\n")
happy = None
for name, rows, _ in frames(text):
    if name == "happy":
        happy = [list(r) for r in rows]
g = [[{"n": "c", "d": "b"}.get(c, c) for c in r] for r in happy]
for x in range(12, 20):
    g[2][x] = "l"; g[4][x] = "l"
g[3][11] = "l"; g[3][20] = "l"
for x in range(12, 20):
    g[3][x] = "b"
pt.write_text(text + "\n@angel\n" + "\n".join("".join(r) for r in g) + "\n")
