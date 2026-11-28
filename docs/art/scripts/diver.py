"""Draws the Diver (a night worker in a scuba suit) in the painted style, plus the sea creatures
he summons. Run from the repo root: python3 docs/art/scripts/diver.py"""
from pathlib import Path

SP = Path("assets/px/sprites")
MAT = {
    "suit": ("f", "s", "d", "n", "q"),
    "panel": ("x", "u", "q", "s", "u"),
    "tank": ("l", "e", "C", "D", "y"),
    "skin": ("m", "m", "A", "B", "B"),
    "fin": ("i", "w", "v", "n", "i"),
    "metal": ("x", "f", "s", "d", "f"),
    "glove": ("s", "d", "n", "k", "s"),
    "strap": ("s", "d", "n", "k", "d"),
}
class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.g = [["." for _ in range(w)] for _ in range(h)]

    def px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.g[y][x] = c

    def shade(self, mat, x, y, cx, cy, rx, ry):
        hi, base, sh, deep, rim = MAT[mat]
        nx, ny = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
        d = -0.62 * nx - 0.78 * ny
        if nx > 0.8 and ny > -0.6:
            return rim
        return hi if d > 0.55 else base if d > -0.15 else sh if d > -0.75 else deep

    def oval(self, mat, cx, cy, rx, ry):
        for y in range(int(cy - ry - 1), int(cy + ry + 2)):
            for x in range(int(cx - rx - 1), int(cx + rx + 2)):
                if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1.0:
                    self.px(x, y, self.shade(mat, x, y, cx, cy, rx, ry))

    def limb(self, mat, x0, y0, x1, y1):
        hi, base, sh, deep, rim = MAT[mat]
        w = x1 - x0 + 1
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                f = (x - x0 + 0.5) / w
                self.px(x, y, hi if f < 0.25 else base if f < 0.6 else sh if f < 0.85 else rim)

    def seg(self, mat, a, b, r):
        n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2) + 1
        for i in range(n + 1):
            t = i / n
            self.oval(mat, a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, r, r)

    def box(self, mat, x0, y0, x1, y1):
        cx, cy, rx, ry = (x0 + x1 + 1) / 2, (y0 + y1 + 1) / 2, (x1 - x0 + 1) / 2, (y1 - y0 + 1) / 2
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.px(x, y, self.shade(mat, x, y, cx, cy, rx * 1.15, ry * 1.15))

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


def diver(frame):
    c = Canvas(32, 64)
    wave = frame % 2
    for x0, x1 in ((5, 15), (17, 27)):
        for y in range(58, 63):
            for x in range(x0, x1 + 1):
                c.px(x, y, "w" if y < 60 else "v")
        for x in range(x0 + 1, x1, 3):
            for y in range(58, 63):
                c.px(x, y, "i" if y == 58 else "v")
    c.limb("suit", 11, 47, 15, 58)
    c.limb("suit", 17, 47, 21, 58)
    c.limb("tank", 23, 25, 28, 46)
    c.oval("suit", 16, 38, 9, 11)
    c.seg("suit", (8, 30), (4, 40), 2.4)
    c.seg("suit", (4, 40), (5, 45), 2.2)
    c.seg("suit", (24, 30), (28, 26), 2.3)
    c.seg("suit", (28, 26), (29, 19 - wave * 2), 2.1)
    c.oval("glove", 29, 17 - wave * 2, 2.4, 2.4)
    c.box("panel", 3, 45, 9, 50)
    c.oval("suit", 16, 16, 9.5, 10)
    c.outline()
    for y in range(29, 47):
        c.px(9, y, "u"); c.px(10, y, "q")
    for y in range(28, 46):
        c.px(16, y, "f" if y % 3 else "s")
    c.px(16, 28, "l"); c.px(16, 29, "y")
    for x0 in (12, 19):
        for y in range(27, 45):
            c.px(x0, y, "d"); c.px(x0 + 1, y, "n" if y % 4 else "s")
        c.px(x0, 37, "l"); c.px(x0 + 1, 37, "y"); c.px(x0, 38, "o"); c.px(x0 + 1, 38, "o")
    for x in range(8, 25):
        c.px(x, 45, "n"); c.px(x, 46, "k")
    c.px(15, 45, "l"); c.px(16, 45, "l"); c.px(15, 46, "y"); c.px(16, 46, "o")
    for leg in (11, 17):
        for x in range(leg, leg + 5):
            c.px(x, 52, "u" if x < leg + 2 else "q")
            c.px(x, 53, "q")
    for x in range(22, 30):
        c.px(x, 23, "f" if x < 26 else "s"); c.px(x, 24, "s")
    c.px(25, 22, "x"); c.px(26, 22, "f"); c.px(25, 21, "f")
    for y in range(25, 47, 5):
        c.px(24, y, "l")
    for x in range(7, 26):
        c.px(x, 26, "u" if x < 13 else "q")
        c.px(x, 27, "s")
    for x in range(8, 25):
        for y in range(10, 24):
            if ((x + 0.5 - 16) / 7.6) ** 2 + ((y + 0.5 - 16.5) / 5.8) ** 2 <= 1.0:
                c.px(x, y, "k")
    for x in range(8, 25):
        for y in range(10, 24):
            if ((x + 0.5 - 16) / 6.6) ** 2 + ((y + 0.5 - 16.5) / 4.9) ** 2 <= 1.0:
                c.px(x, y, "m" if x < 18 else "A")
    for x, y, col in ((11, 14, "j"), (12, 14, "j"), (13, 14, "j"), (19, 14, "j"), (20, 14, "j"), (21, 14, "j"),
                      (12, 16, "k"), (13, 16, "k"), (19, 16, "k"), (20, 16, "k"), (12, 15, "x"), (19, 15, "x"),
                      (16, 18, "A"), (17, 18, "B"), (10, 18, "F"), (11, 18, "F"), (21, 18, "F"), (22, 18, "F")):
        c.px(x, y, col)
    for i in range(5):
        c.px(10 + i, 13 + (1 if i > 2 else 0), "x") if i < 3 else None
    c.px(10, 13, "x"); c.px(11, 12, "x"); c.px(12, 12, "u"); c.px(10, 14, "u")
    for x in range(14, 19):
        c.px(x, 21, "k")
    c.px(15, 22, "s"); c.px(16, 22, "s"); c.px(17, 22, "s")
    for y in range(4, 20):
        c.px(25, y, "l" if y > 6 else "h")
        c.px(26, y, "y" if y > 6 else "D")
    c.px(24, 19, "y"); c.px(23, 20, "o"); c.px(22, 21, "o"); c.px(21, 21, "y")
    c.px(25, 3, "k"); c.px(26, 3, "k")
    for x in range(18, 23):
        c.px(x, 23, "k")
    c.px(22, 22, "k")
    for x in range(3, 10):
        c.px(x, 47, "l" if x % 2 else "y")
    c.px(5, 46, "k"); c.px(6, 46, "k"); c.px(4, 48, "e"); c.px(7, 48, "e")
    for x, y in ((27, 15 - wave * 2), (28, 14 - wave * 2), (30, 14 - wave * 2), (31, 15 - wave * 2)):
        c.px(x, y, "n")
    bubbles = [(21, 6 - frame * 2, 1), (19, 2 + frame, 0), (23, 1 + (frame * 3) % 5, 0)]
    for bx, by, big in bubbles:
        by %= 18
        c.px(bx, by, "u"); c.px(bx + 1, by, "q") if big else None
        c.px(bx, by - 1, "x")
    return c.text()


def town(frame):
    c = Canvas(16, 32)
    for x0, x1 in ((2, 7), (8, 13)):
        for x in range(x0, x1 + 1):
            c.px(x, 30, "w"); c.px(x, 31, "v")
    c.limb("suit", 5, 23, 7, 29)
    c.limb("suit", 8, 23, 10, 29)
    c.limb("tank", 11, 13, 14, 23)
    c.oval("suit", 8, 19, 5, 6)
    c.limb("suit", 2, 15, 4, 22)
    c.limb("suit", 12, 10 - frame, 14, 17)
    c.oval("suit", 8, 8, 5, 5.5)
    c.outline()
    for y in range(14, 24):
        c.px(4, y, "u")
    for y in range(14, 23):
        c.px(8, y, "f" if y % 2 else "s")
    for x in range(4, 13):
        c.px(x, 13, "q")
    for x in range(3, 14):
        for y in range(4, 12):
            if ((x + 0.5 - 8) / 4.2) ** 2 + ((y + 0.5 - 8) / 3.2) ** 2 <= 1.0:
                c.px(x, y, "k")
            if ((x + 0.5 - 8) / 3.4) ** 2 + ((y + 0.5 - 8) / 2.5) ** 2 <= 1.0:
                c.px(x, y, "m" if x < 9 else "A")
    c.px(6, 8, "k"); c.px(10, 8, "k"); c.px(5, 7, "x"); c.px(6, 6, "x"); c.px(5, 9, "F"); c.px(11, 9, "F")
    for y in range(1, 9):
        c.px(13, y, "l" if y > 2 else "h")
    c.px(12, 9, "o")
    c.px(3, 23, "n"); c.px(13, 9 - frame, "n")
    for x in range(6, 11):
        c.px(x, 22, "k")
    c.px(8, 22, "l")
    return c.text()


def mirror(rows):
    return ["".join(reversed(r)) for r in rows]


def sprite(name, desc, rows):
    w = len(rows[0])
    assert all(len(r) == w for r in rows), name
    (SP / f"{name}.txt").write_text(f"# {name} {w}x{len(rows)}\n# {desc}\n\n@sprite\n" + "\n".join(rows) + "\n")


SHARK = [
    "...........kk...............",
    "..........ksfk..............",
    ".........ksffk..............",
    "........kssffk..............",
    ".....kkkksssfkkkkkkk.....kk.",
    "...kkssssssssssssssskk..ksk.",
    "..ksxssssssssssddddddsk.ksk.",
    ".ksxkxsssskskskdddddddkksdk.",
    "kssssssssssssssdddddddddddk.",
    "kmmmkmkmmmmmmmmmmmmmdddkkk..",
    ".kmmmmmmmmmmmmmmmmmkdkdk.kk.",
    "..kkkmmmmmmmmmmkkkkk.kdk.ksk",
    ".....kkkkkkkkfdk......kk..kk",
    "............kkk.............",
]
FISH = {
    "clown": ["....kkk.....", "...kelek..kk", "..kemmmek.kek", ".keekmkeekeek", "kxeemmmeeeeek", "kemkmmmkeeek.", ".keemmmeekek.", "..kkeeekk.kk.", "....kkk......"],
    "tang": ["....kkkk....", "...kqqqqk..k", "..kuqkkqqk.kl", ".kuqkqqkqqkll", "kxqqqqqkqqlyk", ".kqqqkqqqqkll", "..kqqqqqqk.kl", "...kkqqkk...k", ".....kk......"],
    "yellow": ["....kk......", "...klllk...k", "..kllyllk.ky", ".klxllyllkyy", "klmkllyllyyk", ".kllllyllkyy", "..kllyllk.ky", "...kkkkk...k", "............"],
}
FISH = {k: [r.ljust(13, ".")[:13] for r in v] for k, v in FISH.items()}

if __name__ == "__main__":
    alias = "@down_2 = down_0\n@down_3 = down_1\n" + "".join(f"@{d}_{k} = down_{k % 2}\n" for d in ("up", "left", "right") for k in range(4))
    paint = "# Painted: lit from the top left, rounded forms, a cool rim on the shadow side.\n"
    (SP / "diver_battle.txt").write_text("# diver_battle 32x64\n# The Diver: a night worker in a dark wetsuit with aqua stripes, an orange air tank, a round glass mask and green fins. Bubbles rise.\n"
        + paint + "# rules: viewpoint, outline, characters\n\n" + "".join(f"@idle_{i}\n{diver(i)}\n\n" for i in range(4)))
    (SP / "diver.txt").write_text("# diver 16x32\n# The town sheet: diver_battle at half size, with the mask drawn again by hand.\n"
        + paint + "# rules: viewpoint, outline, characters\n\n" + f"@down_0\n{town(0)}\n\n@down_1\n{town(1)}\n\n" + alias)
    sprite("shark_l", "A shark swimming left: grey back, white belly, a tall fin and a row of teeth.", SHARK)
    sprite("shark_r", "A shark swimming right.", mirror(SHARK))
    for kind, rows in FISH.items():
        sprite(f"fish_{kind}_l", f"A {kind} fish swimming left.", rows)
        sprite(f"fish_{kind}_r", f"A {kind} fish swimming right.", mirror(rows))
    sprite("puffer", "A pufferfish, small and calm, with a speckled back.", ["...kkkkk...", "..klllllkk.", ".klmllolyyk", "kxlmkllyyyk", "klllllyyyok", "klmlllyyyok", ".kllyyyyok.", "..kkkkkkk.."])
    sprite("puffer_big", "A pufferfish all puffed up, spikes out.", ["k....k....k", ".k..klk..k.", "..kkllykk..", ".klxllllyk.", "kllmkllyyyk", "kkllllyoyyk", "klmllllyyok", ".kllyyyyok.", "..kkyyokk..", ".k..kok..k.", "k....k....k"])
    sprite("spine", "A pufferfish spine.", ["..k.", ".kmk", "klyk", ".kk."])
    sprite("jelly", "A glassy pink jellyfish with frilly stinging tentacles.", ["...kkkkk...", "..kxxFFFk..", ".kxFFFFFBk.", "kFxFFFFFFBk", "kFFFFFFFBBk", "kBFBFBFBFBk", ".kkFkFkFkk.", ".F.E.F.E.F.", "..F.E.F.E..", ".E.F...F.E.", "..F.E..E.F.", ".F...E...F."])
