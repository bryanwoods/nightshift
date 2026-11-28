"""Paints the grocery store and furnace room tiles in the town's style: light from the top left,
lit edges up and left, shadow down and right, round things shaded in three or four tones.
Run from the repo root: python3 docs/art/scripts/painted_rooms.py"""
import math
from pathlib import Path

TILES = Path("assets/px/tiles")


class T:
    def __init__(self, fill="."):
        self.g = [[fill] * 16 for _ in range(16)]

    def px(self, x, y, c):
        if 0 <= x < 16 and 0 <= y < 16:
            self.g[y][x] = c

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.px(x, y, c)

    def bevel(self, x0, y0, x1, y1, base, light, dark, edge=None):
        self.rect(x0, y0, x1, y1, base)
        for x in range(x0, x1 + 1):
            self.px(x, y0, light)
            self.px(x, y1, dark)
        for y in range(y0, y1 + 1):
            self.px(x0, y, light)
            self.px(x1, y, dark)
        if edge:
            self.px(x1, y0, base)
            self.px(x0, y1, base)

    def ball(self, cx, cy, r, tones):
        hi, base, sh, deep = tones
        for y in range(int(cy - r - 1), int(cy + r + 2)):
            for x in range(int(cx - r - 1), int(cx + r + 2)):
                dx, dy = x + 0.5 - cx, y + 0.5 - cy
                if dx * dx + dy * dy <= r * r:
                    d = -(dx * 0.62 + dy * 0.78) / max(r, 0.5)
                    self.px(x, y, hi if d > 0.5 else base if d > -0.1 else sh if d > -0.6 else deep)

    def can(self, x, y, label):
        for dy in range(5):
            self.px(x, y + dy, "x" if dy == 0 else label[0])
            self.px(x + 1, y + dy, "m" if dy == 0 else label[1])
            self.px(x + 2, y + dy, "f" if dy == 0 else label[2])
        self.px(x, y + 2, "m")
        self.px(x + 1, y + 2, "y")

    def write(self, path, name, desc, rules):
        rows = ["".join(r) for r in self.g]
        assert all(len(r) == 16 for r in rows) and "." not in "".join(rows), name
        Path(path).write_text(f"# {name} 16x16\n# {desc}\n# rules: {rules}\n\n@tile\n" + "\n".join(rows) + "\n")


def grocery():
    d = TILES / "grocery_night"
    t = T("n")
    t.rect(0, 0, 15, 0, "k")
    for y in range(1, 12):
        for x in range(16):
            if (x * 7 + y * 3) % 11 == 0:
                t.px(x, y, "d")
    t.rect(0, 12, 15, 12, "v")
    t.rect(0, 13, 15, 13, "w")
    t.rect(0, 14, 15, 14, "i")
    t.rect(0, 15, 15, 15, "k")
    t.write(d / "wall.txt", "wall", "The store's ceiling edge, painted: a lit green trim under the dark.", "viewpoint, walls")

    def face(t):
        t.rect(0, 0, 15, 15, "i")
        t.rect(0, 0, 15, 1, "v")
        t.rect(0, 2, 15, 2, "u")
        for x in range(0, 16, 4):
            t.px(x, 3, "u")
        t.rect(0, 9, 15, 9, "x")
        t.rect(0, 10, 15, 10, "w")
        t.rect(0, 11, 15, 11, "v")
        t.rect(0, 13, 15, 14, "v")
        t.rect(0, 13, 15, 13, "w")
        t.rect(0, 15, 15, 15, "n")
        for x in (3, 11):
            t.px(x, 6, "x")
        return t

    face(T()).write(d / "wall_face.txt", "wall_face", "Mint store wall, lit from above, with a shaded green stripe and baseboard.", "viewpoint, walls")
    t = face(T())
    t.bevel(1, 1, 14, 9, "m", "x", "f")
    t.rect(1, 1, 14, 1, "k")
    for y in range(1, 10):
        t.px(1, y, "k")
        t.px(14, y, "k")
    t.rect(1, 9, 14, 9, "k")
    for x, y, c in ((3, 3, "l"), (4, 3, "l"), (4, 4, "e"), (5, 4, "l"), (5, 5, "e"), (6, 5, "e"), (6, 6, "C"), (3, 2, "w"), (2, 2, "i")):
        t.px(x, y, c)
    t.ball(10.5, 5.5, 2.4, ("F", "h", "h", "D"))
    t.px(10, 3, "w")
    t.px(9, 4, "m")
    t.write(d / "sign.txt", "sign", "A glowing sign: a painted carrot and a shiny apple.", "viewpoint, walls, warm")

    t = T()
    for y in range(16):
        for x in range(16):
            light = ((x // 8) + (y // 8)) % 2 == 0
            lx, ly = x % 8, y % 8
            c = "x" if light else "u"
            if lx == 7 or ly == 7:
                c = "f" if not light else "u"
            elif lx == 0 or ly == 0:
                c = "m" if light else "x" if (lx + ly) < 3 else "u"
            t.px(x, y, c)
    for i in range(3):
        t.px(2 + i, 5 - i, "m")
        t.px(10 + i, 13 - i, "x")
    t.write(d / "floor.txt", "floor", "Checkered store floor, each square with a lit edge and a soft shadow. A shine runs across it.", "viewpoint")

    def shelf(t):
        t.rect(0, 0, 15, 15, "k")
        t.bevel(0, 0, 15, 2, "j", "o", "D")
        t.rect(1, 3, 14, 6, "n")
        t.bevel(1, 7, 14, 7, "o", "y", "j")
        t.rect(1, 8, 14, 12, "n")
        t.bevel(1, 13, 14, 13, "o", "y", "j")
        t.bevel(0, 14, 15, 15, "j", "o", "D")
        for y in range(3, 14):
            t.px(0, y, "o")
            t.px(15, y, "D")
        t.px(3, 7, "l"); t.px(4, 7, "l")
        t.px(11, 13, "l"); t.px(12, 13, "l")
        return t

    t = shelf(T())
    for x, lab in ((2, "hhD"), (6, "qqs"), (10, "wwv")):
        t.can(x, 2 if x != 6 else 2, lab)
    for x, lab in ((2, "wwv"), (6, "hhD"), (10, "llC")):
        t.can(x, 8, lab)
    t.rect(1, 2, 14, 2, "j")
    t.write(d / "shelf_cans.txt", "shelf_cans", "A wooden shelf of shaded cans with bright labels. The price tags are gone.", "viewpoint, walls")
    t = shelf(T())
    for cx in (3.5, 6.5, 9.5, 12.5):
        t.ball(cx, 5.3, 1.6, ("F", "h", "h", "D"))
        t.px(int(cx), 4, "m")
    for cx in (3.5, 6.5):
        t.ball(cx, 10.5, 1.7, ("l", "e", "e", "C"))
    for cx in (9.5, 12.5):
        t.ball(cx, 10.5, 1.6, ("i", "w", "v", "v"))
        t.px(int(cx), 8, "j")
    t.write(d / "shelf_fruit.txt", "shelf_fruit", "Shiny apples, oranges and pears, each one shaded round.", "viewpoint, walls")

    t = T("k")
    t.bevel(0, 0, 15, 15, "f", "x", "s")
    t.rect(1, 1, 14, 1, "k")
    t.rect(1, 2, 14, 8, "u")
    for y in range(2, 9):
        for x in range(1, 15):
            t.px(x, y, "x" if y < 4 else "u" if y < 7 else "q")
    for x, y, c in ((3, 4, "m"), (4, 4, "F"), (4, 5, "h"), (7, 4, "m"), (8, 5, "l"), (8, 4, "y"), (11, 4, "x"), (12, 5, "w"), (11, 5, "i")):
        t.px(x, y, c)
    for i in range(5):
        t.px(2 + i, 7 - i, "m")
    t.px(9, 7, "m"); t.px(10, 6, "m")
    t.rect(1, 9, 14, 9, "k")
    t.bevel(1, 10, 14, 13, "f", "m", "s")
    t.px(7, 11, "m"); t.px(8, 11, "m")
    t.px(3, 12, "l"); t.px(4, 12, "l")
    t.rect(0, 14, 15, 15, "k")
    t.rect(1, 14, 14, 14, "d")
    t.write(d / "freezer.txt", "freezer", "A humming freezer, painted: frosty glass with a shine streak and tubs of ice cream.", "viewpoint, walls, warm")

    t = T()
    floor = [list(r) for r in (d / "floor.txt").read_text().split("@tile\n")[1].split("\n")[:16]]
    t.g = [r[:] for r in floor]
    t.rect(6, 1, 11, 4, "k")
    t.bevel(7, 1, 11, 4, "s", "f", "d")
    t.px(8, 2, "i"); t.px(9, 2, "w"); t.px(10, 2, "w")
    t.px(8, 3, "l"); t.px(9, 3, "m")
    t.rect(0, 5, 15, 5, "k")
    t.bevel(0, 6, 15, 7, "o", "y", "j")
    t.rect(0, 8, 15, 8, "D")
    t.bevel(0, 9, 15, 14, "w", "i", "v")
    for x in range(2, 15, 4):
        t.px(x, 11, "v"); t.px(x, 12, "v")
    t.rect(0, 15, 15, 15, "k")
    t.write(d / "counter.txt", "counter", "The checkout counter: a lit wooden top, a green front and a register with a glowing screen.", "viewpoint, walls, warm")

    t = T("k")
    t.rect(1, 1, 14, 13, "s")
    for x0 in (2, 9):
        t.rect(x0, 2, x0 + 4, 12, "n")
        for i in range(4):
            t.px(x0 + i, 6 - i, "f")
            t.px(x0 + 1 + i, 11 - i, "d")
    t.rect(7, 1, 8, 13, "s")
    t.px(6, 7, "l"); t.px(6, 8, "l"); t.px(9, 7, "l"); t.px(9, 8, "l")
    t.rect(1, 14, 14, 14, "x")
    t.write(d / "door.txt", "door", "The store's glass doors, with street light shining on them.", "viewpoint, walls, doors, warm")


def furnace():
    d = TILES / "furnace_night"

    def stones(t, rows, base="j", light="o"):
        t.rect(0, 0, 15, 15, "k")
        y = 0
        for i, h in enumerate(rows):
            x = -(i % 2) * 4
            while x < 16:
                w = 7 if (x + i) % 3 else 6
                t.bevel(max(0, x + 1), y + 1, min(15, x + w - 1), y + h - 1, base, light, "D")
                x += w
            y += h
        return t

    stones(T(), (4, 4, 4, 4), "D", "j").write(d / "rock.txt", "rock", "Rough stone blocks, each one lit on its top left edge.", "viewpoint, walls")
    t = stones(T(), (3, 3, 4, 3, 3))
    t.rect(0, 5, 15, 5, "k")
    t.rect(0, 6, 15, 6, "y")
    t.rect(0, 7, 15, 7, "l")
    t.rect(0, 8, 15, 8, "C")
    t.rect(0, 9, 15, 9, "D")
    t.rect(0, 10, 15, 10, "k")
    for x in (4, 12):
        t.rect(x, 5, x + 1, 10, "k")
        t.px(x, 6, "l"); t.px(x + 1, 7, "e")
    t.px(7, 6, "m"); t.px(8, 6, "m")
    t.write(d / "rock_face.txt", "rock_face", "Stone wall with an old copper pipe, round and shiny, held by iron bands.", "viewpoint, walls")

    t = T("k")
    for (x0, y0, x1, y1) in ((0, 0, 8, 6), (9, 0, 15, 5), (9, 6, 15, 11), (0, 7, 8, 15), (9, 12, 15, 15)):
        t.bevel(x0, y0, x1 - 1, y1 - 1, "D", "j", "D")
        t.px(x0, y0, "o")
    for x, y in ((8, 3), (8, 4), (9, 8), (4, 7), (13, 12)):
        t.px(x, y, "C")
    t.px(8, 5, "e")
    t.write(d / "stone.txt", "stone", "Big dark flagstones, lit on their top edges, with red glowing in the cracks.", "viewpoint")

    t = T("e")
    for y in range(16):
        for x in range(16):
            a = math.sin((x + y * 0.5) * math.tau / 16) + math.sin((y - x * 0.5) * math.tau / 16 * 2 + 1.3)
            t.px(x, y, "y" if a > 1.3 else "l" if a > 0.5 else "e" if a > -0.9 else "C")
    for (bx, by, r) in ((4.5, 4.5, 1.3), (11.5, 10.5, 1.5)):
        t.ball(bx, by, r, ("m", "l", "e", "C"))
    for x, y in ((12, 3), (13, 3), (2, 12)):
        t.px(x, y, "D")
    t.write(d / "lava.txt", "lava", "Flowing lava with hot swirls and bubbles. It tiles, so pools join up.", "viewpoint, warm")

    t = stones(T(), (4, 4, 4, 4))
    t.rect(4, 0, 11, 15, "k")
    t.rect(5, 0, 10, 15, "n")
    t.rect(5, 0, 10, 1, "m")
    t.px(7, 0, "l"); t.px(8, 0, "l")
    for x in (4, 11):
        t.rect(x, 0, x, 15, "f" if x == 4 else "d")
    for y in range(3, 16, 3):
        t.rect(5, y, 10, y, "f")
        t.rect(5, y + 1, 10, y + 1, "d")
    t.write(d / "ladder.txt", "ladder", "An iron ladder up to the alley, lit on its left rail. Moonlight leaks down from the hatch.", "viewpoint, walls, doors, warm")


grocery()
furnace()
