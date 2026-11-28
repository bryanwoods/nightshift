"""Draws Tadzio's cat, a British Longhair, in the painted style: blue-grey long fur with strands,
a fluffy ruff, a round face with big copper eyes, little rounded ears and a plumed tail wrapped
around her paws. Four idle frames: rest, blink, tail flick, ear twitch.
Run from the repo root: python3 docs/art/scripts/cat.py"""
import math
from pathlib import Path

W = H = 32
FUR = ("x", "f", "s", "d", "n")
LIGHT = ("x", "x", "f", "s", "d")


def tone(x, y, cx, cy, rx, ry, t):
    nx, ny = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
    d = -0.6 * nx - 0.8 * ny
    return t[0] if d > 0.8 else t[1] if d > 0.25 else t[2] if d > -0.35 else t[3] if d > -0.85 else t[4]


def oval(g, cx, cy, rx, ry, t, tuft=0.0, seed=0.0):
    for y in range(H):
        for x in range(W):
            nx, ny = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
            r = 1.0 + tuft * max(0.0, math.sin(math.atan2(ny, nx) * 11 + seed))
            if nx * nx + ny * ny <= r * r:
                g[y][x] = tone(x, y, cx, cy, rx, ry, t)


def strands(g, x0, x1, y0, y1):
    for x in range(x0, x1):
        for y in range(y0, y1):
            if g[y][x] in "fsd" and (x * 3 + y * 5) % 17 == 0:
                g[y][x] = {"f": "x", "s": "f", "d": "s"}[g[y][x]]
            elif g[y][x] in "fs" and (x * 7 + y * 3) % 19 == 0:
                g[y][x] = {"f": "s", "s": "d"}[g[y][x]]


EYE = ["kllk", "lmke", "lxke", "keek"]


def cat(frame):
    g = [["."] * W for _ in range(H)]
    flick = frame == 2
    oval(g, 15.5, 24, 10.5, 6.5, FUR, 0.08, 1.0)
    for i in range(14):
        t = i / 13
        tx = 27 - t * 19
        ty = 27.5 + math.sin(t * math.pi) * 1.8 - (2.5 * t * t if flick else 0)
        oval(g, tx, ty, 2.6, 2.4, FUR, 0.3, i * 1.7)
    oval(g, 11, 29, 2.6, 1.8, LIGHT)
    oval(g, 20, 29, 2.6, 1.8, LIGHT)
    oval(g, 15.5, 18.5, 10, 3.6, LIGHT, 0.35, 2.0)
    oval(g, 15.5, 11.5, 10.5, 7.2, FUR, 0.12, 4.0)
    for side in (-1, 1):
        ex = 15.5 + side * 6.5
        top = 3 + (1 if frame == 3 and side < 0 else 0)
        for y in range(top, top + 6):
            half = (y - top) * 0.75 + 0.6
            for x in range(int(ex - 3), int(ex + 4)):
                if abs(x + 0.5 - ex) <= half:
                    g[y][x] = "s" if (x + 0.5 - ex) * side > 0 else "f"
        for y in range(top + 2, top + 5):
            g[y][int(ex)] = "B"
        g[top + 4][int(ex) - side] = "F"
    strands(g, 2, 30, 4, 31)
    out = [r[:] for r in g]
    for y in range(H):
        for x in range(W):
            if g[y][x] == ".":
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < W and 0 <= ny < H and g[ny][nx] != ".":
                        out[y][x] = "k"
                        break
    g = out
    for x in range(8, 24):
        if g[17][x] in "sdf":
            g[17][x] = "d"
    for x in range(12, 20):
        for y in range(14, 18):
            if g[y][x] not in "k.":
                g[y][x] = "x" if y < 16 else "f"
    if frame == 1:
        for ex in (9, 19):
            for dx in range(4):
                g[11][ex + dx] = "k"
            g[10][ex] = "d"; g[10][ex + 3] = "d"
    else:
        for ex in (9, 19):
            for dy, row in enumerate(EYE):
                for dx, c in enumerate(row):
                    g[9 + dy][ex + dx] = c
            g[8][ex + 1] = "d"; g[8][ex + 2] = "d"
    g[14][15] = "F"; g[14][16] = "F"; g[13][15] = "B"; g[13][16] = "B"
    g[15][15] = "k"; g[15][16] = "k"
    g[16][14] = "k"; g[16][17] = "k"
    g[15][13] = "F"; g[15][18] = "F"
    for y, dy in ((14, -1), (16, 1)):
        for x in range(0, 6):
            yy = y + (dy if x < 2 else 0)
            if g[yy][x] in ".k":
                g[yy][x] = "f"
        for x in range(26, 32):
            yy = y + (dy if x > 29 else 0)
            if g[yy][x] in ".k":
                g[yy][x] = "f"
    return ["".join(r) for r in g]


frames = "".join(f"@down_{i}\n" + "\n".join(cat(i)) + "\n\n" for i in range(4))
alias = "".join(f"@{d}_{k} = down_{k}\n" for d in ("up", "left", "right") for k in range(4))
Path("assets/px/sprites/house_cat.txt").write_text(
    "# house_cat 32x32\n# Tadzio's cat, a fluffy British Longhair: blue-grey fur, a big ruff, copper eyes and a plumed tail.\n"
    "# Painted: lit from the top left, long-fur strands, tufted edges. Frames: rest, blink, tail flick, ear twitch.\n"
    "# rules: viewpoint, outline, characters\n\n" + frames + alias)
