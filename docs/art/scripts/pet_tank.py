"""Draws Tadzio's big fish tank (2x2 tiles) and the adopted pets that swim in it: Chompy the
spotted wobbegong, Bubbles the goldfish, Shelly the turtle and Pinky the axolotl.
Run from the repo root: python3 docs/art/scripts/pet_tank.py"""
import math
from pathlib import Path

TILES = Path("assets/px/tiles")
SP = Path("assets/px/sprites")


W = 48


def tank():
    g = [["k"] * W for _ in range(32)]
    def px(x, y, c):
        if 0 <= x < W and 0 <= y < 32:
            g[y][x] = c
    for x in range(W):
        px(x, 0, "k"); px(x, 1, "f"); px(x, 2, "s")
    for x in range(18, 30):
        px(x, 1, "l")
    px(23, 2, "y"); px(24, 2, "y")
    for y in range(3, 26):
        for x in range(1, W - 1):
            f = (y - 3) / 22
            px(x, y, "u" if f < 0.1 else "q" if f < 0.45 else "s" if f < 0.85 else "d")
    for x in range(1, W - 1):
        if math.sin(x * 0.7) > 0.2:
            px(x, 3, "x")
    for y in range(4, 26):
        if (y // 2) % 3 != 0:
            for x in (5, 6) if y < 18 else ():
                pass
    for y in range(22, 26):
        for x in range(1, W - 1):
            px(x, y, "y" if (x + y) % 3 else "o")
    for x in range(1, W - 1):
        px(x, 22, "y")
    for (cx, cy, r) in ((5, 23, 2.5), (42, 23, 3), (30, 24, 2)):
        for y in range(int(cy - r), int(cy + 1)):
            for x in range(int(cx - r), int(cx + r) + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                    px(x, y, "f" if x < cx else "s")
    for base, h in ((3, 13), (44, 11), (9, 8), (37, 7)):
        for i in range(h):
            px(base + (1 if (i // 2) % 2 else 0), 21 - i, "w" if i % 3 else "v")
    for i in range(6):
        px(3 + i, 9 - i, "x")
    px(4, 11, "x"); px(10, 4, "x")
    for x in range(W):
        px(x, 26, "k"); px(x, 27, "j"); px(x, 28, "o")
    for y in range(29, 32):
        for x in range(W):
            px(x, y, "j" if 2 < x < W - 3 else "k")
    for y in range(29, 32):
        px(3, y, "k"); px(W - 4, y, "k")
    for y in range(0, 27):
        px(0, y, "k"); px(W - 1, y, "k")
    return g


def write_tiles(g):
    for name, (ox, oy) in {"pet_tank_a": (0, 0), "pet_tank_b": (16, 0), "pet_tank_e": (32, 0), "pet_tank_c": (0, 16), "pet_tank_d": (16, 16), "pet_tank_f": (32, 16)}.items():
        rows = ["".join(g[oy + y][ox:ox + 16]) for y in range(16)]
        (TILES / f"{name}.txt").write_text(f"# {name} 16x16\n# One corner of Tadzio's big fish tank, where the adopted pets live.\n# rules: viewpoint, walls, warm\n\n@tile\n" + "\n".join(rows) + "\n")


def chomp(flick):
    w, h = 32, 16
    g = [["."] * w for _ in range(h)]
    cx, cy, rx, ry = 17.0, 9.0, 10.5, 3.2
    for y in range(h):
        for x in range(w):
            nx, ny = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
            taper = 1.0 if nx < 0.3 else 1.0 - (nx - 0.3) * 0.9
            if nx * nx + (ny / max(taper, 0.2)) ** 2 <= 1.0 and nx < 1.05:
                g[y][x] = "y" if ny < -0.3 else "o" if ny < 0.5 else "j"
    tail = [(27, 6), (28, 5), (29, 4), (28, 6), (29, 6), (27, 7), (28, 7), (28, 8)] if flick else [(27, 9), (28, 9), (29, 10), (28, 10), (29, 11), (28, 11), (27, 10)]
    for x, y in tail:
        g[y][x] = "o"
    for x, y in ((15, 5), (16, 5), (21, 6), (22, 6)):
        g[y][x] = "y"
    for bx, by in ((10, 8), (15, 7), (19, 8), (23, 8), (13, 9), (25, 9)):
        for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):
            if g[by + dy][bx + dx] != ".":
                g[by + dy][bx + dx] = "j"
        g[by][bx] = "m"
    for x, y in ((12, 7), (17, 10), (21, 8), (9, 10), (24, 10)):
        if g[y][x] != ".":
            g[y][x] = "x"
    out = [r[:] for r in g]
    for y in range(h):
        for x in range(w):
            if g[y][x] == ".":
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx_, ny_ = x + dx, y + dy
                    if 0 <= nx_ < w and 0 <= ny_ < h and g[ny_][nx_] != ".":
                        out[y][x] = "k"
                        break
    g = out
    g[8][9] = "k"; g[7][9] = "m"; g[8][10] = "m"; g[7][10] = "m"
    for x, y in ((7, 10), (8, 11), (9, 11)):
        g[y][x] = "D"
    for x in (7, 9, 11, 13):
        g[12][x] = "o"; g[13][x] = "B"
    g[12][8] = "k"; g[12][10] = "k"; g[12][12] = "k"
    g[9][12] = "F"; g[9][13] = "F"
    rows = ["".join(r) for r in g]
    return rows[4:] + ["." * w] * 4


def blank():
    return ["." * 16] * 16


def place(rows, x, y):
    g = [list(r) for r in blank()]
    for dy, r in enumerate(rows):
        for dx, c in enumerate(r):
            if c != ".":
                g[y + dy][x + dx] = c
    return ["".join(r) for r in g]


GOLD = ["......m.", "......m.", "..kkk..k", ".keeekke", "kmkleeek", "kmeeeeke", ".kkkkk.k"]
TURTLE = ["...kkkk...", "..kmmwvk..", ".kvwvwvwkk", "kvwvwvwvkA", ".kkkkkkk.k", "..kA..kA.."]
AXOLOTL = ["F.F..........", ".FkkkkkkkF...", "kFmmFFFFFFkk.", "kFkFFFFFFFFFk", "kFFFFFkkkkkk.", ".kkFk..kFk..."]


def sheet(name, desc, f0, f1, size="16x16"):
    frames = f"@down_0\n" + "\n".join(f0) + "\n\n@down_1\n" + "\n".join(f1) + "\n\n"
    alias = "@down_2 = down_0\n@down_3 = down_1\n" + "".join(f"@{d}_{k} = down_{k % 2}\n" for d in ("up", "left", "right") for k in range(4))
    (SP / f"{name}.txt").write_text(f"# {name} {size}\n# {desc}\n# rules: viewpoint, outline\n\n" + frames + alias)


write_tiles(tank())
sheet("pet_chomp", "Chompy, a very cute spotted wobbegong: a flat carpet shark with pale-ringed spots, a frilly beard and rosy cheeks. Its tail swishes.", chomp(False), chomp(True), "32x16")
sheet("pet_bubbles", "Bubbles the goldfish, bobbing near the top of the tank.", place(GOLD, 4, 2), place(GOLD, 4, 3))
sheet("pet_shelly", "Shelly the sea turtle, paddling slowly.", place(TURTLE, 3, 6), place(TURTLE, 4, 6))
sheet("pet_pinky", "Pinky the axolotl, smiling, with frilly pink gills.", place(AXOLOTL, 2, 8), place(AXOLOTL, 2, 9))
