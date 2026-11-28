"""Paints the aquarium's tiles, its door on the Square and the pet tank for Tadzio's bedroom.
Run from the repo root: python3 docs/art/scripts/aquarium_tiles.py"""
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

    def stamp(self, x, y, rows):
        for dy, r in enumerate(rows):
            for dx, c in enumerate(r):
                if c != ".":
                    self.px(x + dx, y + dy, c)

    def write(self, path, name, desc, rules):
        rows = ["".join(r) for r in self.g]
        assert all(len(r) == 16 for r in rows) and "." not in "".join(rows), name
        Path(path).write_text(f"# {name} 16x16\n# {desc}\n# rules: {rules}\n\n@tile\n" + "\n".join(rows) + "\n")


def water(t, y0, y1):
    for y in range(y0, y1 + 1):
        f = (y - y0) / max(1, y1 - y0)
        for x in range(1, 15):
            t.px(x, y, "u" if f < 0.15 else "q" if f < 0.5 else "s" if f < 0.85 else "d")
    for x in range(1, 15):
        if math.sin(x * 0.9) > 0.3:
            t.px(x, y0, "x")


def tank(fishes, shark=False):
    t = T("k")
    t.rect(0, 0, 15, 15, "k")
    water(t, 1, 13)
    t.stamp(2, 9, [".v..", "vw.v", ".vw.", "v.wv", ".v.v"])
    t.stamp(11, 10, ["w.v", ".vw", "v.v", ".v."])
    for x in range(1, 15):
        t.px(x, 13, "y" if x % 3 else "o")
    for x, y, rows in fishes:
        t.stamp(x, y, rows)
    if shark:
        t.stamp(2, 4, ["....kk......", "kkkkffkkkkk.", "kffffffffffk", ".kmmmmmmmmkk", "..kkkkkkkk.."])
    t.px(13, 3, "x"); t.px(12, 5, "x"); t.px(13, 7, "u")
    for i in range(4):
        t.px(2 + i, 6 - i if i < 3 else 3, "m") if not shark else None
    t.px(1, 2, "m"); t.px(2, 2, "m")
    t.rect(0, 14, 15, 15, "s")
    t.rect(0, 15, 15, 15, "d")
    return t


def main():
    d = TILES / "aquarium_night"
    t = T("n")
    t.rect(0, 0, 15, 0, "k")
    for y in range(1, 13):
        for x in range(16):
            if math.sin(x * 0.7 + y * 1.3) > 0.85:
                t.px(x, y, "d")
    t.rect(0, 13, 15, 13, "q")
    t.rect(0, 14, 15, 14, "u")
    t.rect(0, 15, 15, 15, "k")
    t.write(d / "wall.txt", "wall", "The aquarium's dark ceiling edge with an aqua trim.", "viewpoint, walls")

    t = T("d")
    for y in range(16):
        for x in range(16):
            w = math.sin(x * 0.8 + y * 0.35) + math.sin(x * 0.3 - y * 0.9)
            t.px(x, y, "s" if w > 1.3 else "d" if w > -1.2 else "n")
    t.rect(0, 13, 15, 14, "n")
    t.rect(0, 15, 15, 15, "k")
    t.write(d / "wall_face.txt", "wall_face", "Deep blue wall with wavy light from the tanks dancing on it.", "viewpoint, walls")

    clown = ["kekk", "emek", "kekk"]
    tang = ["kqqk", "qkqx", "kqqk"]
    yellow = ["klk.", "lllk", "kyk."]
    tank([(4, 4, clown), (9, 7, tang), (6, 10, yellow)]).write(d / "tank.txt", "tank", "A glowing fish tank with kelp, sand and little fish.", "viewpoint, walls, warm")
    tank([(10, 9, yellow)], shark=True).write(d / "tank_shark.txt", "tank_shark", "A big tank. A shark glides past the glass.", "viewpoint, walls, warm")

    t = T("s")
    for y in range(16):
        for x in range(16):
            edge = x % 8 == 7 or y % 8 == 7
            c = math.sin(x * 0.9 + y * 0.6) + math.sin(x * 0.4 - y * 1.1)
            t.px(x, y, "d" if edge else "u" if c > 1.5 else "q" if c > 0.9 else "s")
    t.write(d / "floor.txt", "floor", "Blue tiles with rippling light from the tanks on them.", "viewpoint")

    def planter(t):
        t.rect(3, 11, 12, 15, "k")
        t.rect(4, 11, 11, 14, "j")
        t.rect(4, 11, 11, 11, "o")
        t.rect(4, 14, 11, 14, "D")
        return t

    floor = [r[:] for r in T().g]
    base = [list(r) for r in (d / "floor.txt").read_text().split("@tile\n")[1].split("\n")[:16]]
    t = T(); t.g = [r[:] for r in base]
    planter(t)
    t.stamp(4, 1, ["..v.....", ".vw..v..", ".vw.vw..", "..vw.v..", ".v.wvw.v", ".vw.v.vw", "..v.wv.v", ".vw.v.v.", "..v.v.v."])
    t.px(6, 2, "i"); t.px(9, 5, "i")
    t.write(d / "kelp.txt", "kelp", "A planter of tall wavy kelp.", "viewpoint, walls")
    t = T(); t.g = [r[:] for r in base]
    planter(t)
    t.stamp(3, 3, ["..F...h...", ".FkF.hkh..", "..F.F.h.e.", ".FBF..hkeh", "..FFhhh.e.", "...FBhhe..", "....FBe..."])
    t.px(5, 3, "m"); t.px(9, 4, "m")
    t.write(d / "coral.txt", "coral", "A planter of pink and orange coral.", "viewpoint, walls")

    t = T(); t.g = [r[:] for r in base]
    t.rect(0, 5, 15, 15, "k")
    t.rect(0, 6, 15, 7, "o")
    t.rect(0, 6, 15, 6, "y")
    t.rect(0, 8, 15, 14, "j")
    t.rect(1, 9, 14, 13, "D")
    t.stamp(2, 0, ["..kk..", ".kmmk.", "klmmlk", ".kllk.", "..kk.."])
    t.stamp(9, 1, ["kkkkk", "kmmmk", "kmhmk", "kkkkk"])
    t.stamp(3, 10, ["kqqk..kllk", "kqxk..kyyk"])
    t.write(d / "desk.txt", "desk", "The adoption desk, with a lamp and a little sign: ADOPT A FRIEND.", "viewpoint, walls, warm")

    t = T("k")
    t.rect(1, 1, 14, 13, "s")
    for x0 in (2, 9):
        t.rect(x0, 2, x0 + 4, 12, "q")
        for i in range(4):
            t.px(x0 + i, 6 - i, "u")
    t.rect(7, 1, 8, 13, "s")
    t.px(6, 7, "l"); t.px(6, 8, "l"); t.px(9, 7, "l"); t.px(9, 8, "l")
    t.rect(1, 14, 14, 14, "u")
    t.write(d / "door.txt", "door", "The aquarium's glass doors, glowing blue from the tanks.", "viewpoint, walls, doors, warm")

    t = T("n")
    t.rect(0, 0, 15, 0, "f")
    t.rect(0, 1, 15, 3, "k")
    t.rect(1, 1, 14, 2, "q")
    t.stamp(3, 1, ["kek.kqk.kl", "eme.qxq.ll"])
    t.rect(0, 4, 15, 4, "s")
    t.rect(2, 5, 13, 15, "k")
    t.rect(3, 6, 12, 15, "s")
    for x0 in (4, 9):
        t.rect(x0, 7, x0 + 2, 14, "q")
        t.px(x0, 8, "u"); t.px(x0 + 1, 9, "u")
    t.rect(7, 6, 8, 15, "s")
    t.px(6, 10, "l"); t.px(6, 11, "l"); t.px(9, 10, "m"); t.px(9, 11, "m")
    t.write(TILES / "town_night/aquarium_door.txt", "aquarium_door", "The aquarium's door on the Square, under a sign of three fish.", "viewpoint, walls, doors, warm")



main()
