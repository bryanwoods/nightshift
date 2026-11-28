"""Draws Hi-Score, a walking arcade machine with a screen for a face, in the painted style:
lit from the top left, a cool rim on the shadow side. Also its projectiles.
Run from the repo root: python3 docs/art/scripts/hiscore.py"""
from pathlib import Path

SP = Path("assets/px/sprites")
MAT = {
    "cab": ("E", "p", "d", "n", "q"),
    "trim": ("x", "u", "q", "s", "q"),
    "panel": ("f", "s", "d", "n", "d"),
    "limb": ("f", "s", "d", "n", "d"),
}


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.g = [["." for _ in range(w)] for _ in range(h)]

    def px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.g[y][x] = c

    def box(self, mat, x0, y0, x1, y1):
        hi, base, sh, deep, rim = MAT[mat]
        cx, cy, rx, ry = (x0 + x1 + 1) / 2, (y0 + y1 + 1) / 2, (x1 - x0 + 1) / 2, (y1 - y0 + 1) / 2
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                nx, ny = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
                d = -0.62 * nx - 0.78 * ny
                c = rim if nx > 0.82 else hi if d > 0.6 else base if d > -0.2 else sh if d > -0.8 else deep
                if x == x0:
                    c = hi
                self.px(x, y, c)

    def outline(self):
        out = [r[:] for r in self.g]
        for y in range(self.h):
            for x in range(self.w):
                if self.g[y][x] == ".":
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < self.w and 0 <= ny < self.h and self.g[ny][nx] not in ".k":
                            out[y][x] = "k"
                            break
        self.g = out

    def text(self):
        return "\n".join("".join(r) for r in self.g)


FACES = {
    0: ["..ww......ww..", ".w..w....w..w.", "..............", "....w....w....", ".....wwww....."],
    1: ["..ww......ww..", ".wwww....wwww.", "..............", "....w....w....", ".....wwww....."],
    2: ["..ww..........", ".w..w...wwww..", "..............", "....w....w....", ".....wwww....."],
    3: [".ww........ww.", "..ww......ww..", "..............", "...wwwwwwww...", "....w....w...."],
}


def big(frame):
    c = Canvas(32, 64)
    c.box("limb", 10, 56, 13, 61)
    c.box("limb", 19, 56, 22, 61)
    c.box("panel", 8, 61, 14, 62)
    c.box("panel", 18, 61, 24, 62)
    c.box("cab", 5, 8, 26, 56)
    c.box("panel", 5, 4, 26, 12)
    c.box("limb", 1, 30, 4, 33)
    c.box("limb", 0, 33 - (2 if frame % 2 else 0), 3, 44 - (2 if frame % 2 else 0))
    c.box("limb", 27, 30, 30, 33)
    c.box("limb", 28, 24 + (2 if frame % 2 else 0), 31, 33)
    c.box("panel", 7, 36, 24, 42)
    c.outline()
    for x in range(7, 25):
        c.px(x, 5, "k"); c.px(x, 11, "k")
    for x in range(6, 26):
        c.px(x, 6 if x % 2 == frame % 2 else 10, "l")
    word = ["l.l.lll", "l.l..l.", "lll..l.", "l.l..l.", "l.l.lll"]
    for r, row in enumerate(word):
        for i, ch in enumerate(row):
            if ch != ".":
                c.px(12 + i, 6 + r, "m" if (i + r + frame) % 4 else "y")
    c.px(11, 7, "e"); c.px(20, 9, "e")
    for y in range(14, 33):
        for x in range(8, 24):
            c.px(x, y, "k")
    for x in range(8, 24):
        c.px(x, 14, "s"); c.px(x, 32, "s")
    for y in range(14, 33):
        c.px(8, y, "s"); c.px(23, y, "s")
    for y in range(16, 31, 2):
        for x in range(9, 23):
            c.px(x, y, "n")
    for r, row in enumerate(FACES[frame]):
        for i, ch in enumerate(row):
            if ch != ".":
                c.px(9 + i, 19 + r * 2, "w")
                c.px(9 + i, 20 + r * 2, "i" if ch == "w" else "n")
    c.px(10, 15, "x"); c.px(11, 15, "x"); c.px(10, 16, "u")
    c.px(11, 38, "k"); c.px(11, 37, "k"); c.px(10, 36, "h"); c.px(11, 36, "h"); c.px(12, 36, "h")
    for x, col in ((16, "h"), (19, "w"), (22, "l")):
        c.px(x, 39, col); c.px(x + 1, 39, col); c.px(x, 40, "k" if col != "l" else "e"); c.px(x + 1, 40, "k" if col != "l" else "e")
    for y in range(46, 52):
        c.px(15, y, "k"); c.px(16, y, "k")
    c.px(15, 47, "l"); c.px(16, 47, "l")
    for y in range(9, 56, 4):
        c.px(6, y, "q")
    c.px(0, 44 - (2 if frame % 2 else 0), "l"); c.px(1, 44 - (2 if frame % 2 else 0), "y")
    return c.text()


def small(frame):
    b = [list(r) for r in big(frame).split("\n")]
    c = Canvas(16, 32)
    for y in range(32):
        for x in range(16):
            block = [b[y * 2 + dy][x * 2 + dx] for dy in (0, 1) for dx in (0, 1)]
            filled = [v for v in block if v not in ".k"]
            if len(filled) >= 2:
                c.px(x, y, max(set(filled), key=filled.count))
    c.outline()
    for x in range(4, 12):
        for y in range(7, 16):
            c.px(x, y, "k")
    c.px(5, 10, "w"); c.px(6, 10, "w"); c.px(9, 10, "w"); c.px(10, 10, "w")
    c.px(6, 13, "w"); c.px(7, 14, "w"); c.px(8, 14, "w"); c.px(9, 13, "w")
    for x in range(4, 12):
        c.px(x, 3, "l" if (x + frame) % 2 else "m")
    return c.text()


paint = "# Painted: lit from the top left, rounded forms, a cool rim on the shadow side.\n"
(SP / "hiscore_battle.txt").write_text("# hiscore_battle 32x64\n# Hi-Score: a walking arcade machine. Its screen is its face, its marquee lights chase, and it holds a coin.\n"
    + paint + "# rules: viewpoint, outline, characters\n\n" + "".join(f"@idle_{i}\n{big(i)}\n\n" for i in range(4)))
alias = "@down_2 = down_0\n@down_3 = down_1\n" + "".join(f"@{d}_{k} = down_{k % 2}\n" for d in ("up", "left", "right") for k in range(4))
(SP / "hiscore.txt").write_text("# hiscore 16x32\n# The town sheet: hiscore_battle at half size, with the face drawn again by hand.\n"
    + paint + "# rules: viewpoint, outline, characters\n\n" + f"@down_0\n{small(0)}\n\n@down_1\n{small(1)}\n\n" + alias)
for name, desc, rows in (
    ("shadow_puff", "A shadow puff from Moth Maze, chasing in straight lines.", ["..kkkk..", ".kppppk.", "kpmkpmkk"[:8], "kpkkpkkk"[:8], "kppppppk", "kppppppk", "kpkppkpk", ".k.kk.k."]),
    ("moon_ball", "A bouncing moon from Moon Bounce.", ["..kkkk..", ".kmmmmk.", "kmxmmfmk", "kmmmmmfk", "kmfmmmfk", "kmmmmffk", ".kffffk.", "..kkkk.."]),
    ("cat_head", "Long Cat's head.", ["k.k..k.k", "kokkkkok", "kooooook", "kokooook", "kooooook", "koFookok", ".kkkkkk.", "........"]),
    ("cat_seg", "A piece of Long Cat's long body.", ["........", ".kkkkkk.", "kyoooook", "koooCook", "kooCoook", "koooooDk", ".kkkkkk.", "........"]),
):
    (SP / f"{name}.txt").write_text(f"# {name} 8x8\n# {desc}\n\n@sprite\n" + "\n".join(rows) + "\n")
