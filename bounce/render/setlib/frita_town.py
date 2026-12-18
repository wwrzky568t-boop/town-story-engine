"""frita_town: a small, cosy town square at night (saved set; metadata in frita_town.json). Built for the Papa
Frita video (2026-12-18).

Actors stand on a cobbled plaza around the origin. Behind them (-y) a row of colourful two-storey townhouses
(pink, yellow, blue, mint) with white trim, lit windows, shutters and flower boxes; more houses line both sides
(x +-26) and the far side behind the camera (+y), so every angle shows town. Warm streetlamps with real point
lights stand at the plaza corners. Looks: night (default), dusk, day.
"""
import maze_kit as M
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane

WALLS = ("#f4a6b8", "#f7d36b", "#8fc6ea", "#a8e0c0", "#f2b58a", "#c9b3ef")
SHUT = ("#2f8f6a", "#e0a32a", "#3b6fb5", "#c2410c", "#7c3aed")
ROOFS = ("#7b3fa0", "#b5452f", "#3f5f8a", "#a8326b")
FLOWERS = ("#ff5c8a", "#ffd23f", "#7c5cff", "#ff8a3d", "#ffffff")


def townhouse(B, rng, x, y, face, w=10.0, d=8.0, h=13.0, night=True):
    """A two-storey house. face: (fx, fy) unit direction the front looks at (one axis)."""
    fx, fy = face
    W_, D_ = (d, w) if fx else (w, d)
    wall = mat("ft_wall_%d" % rng.randrange(len(WALLS)), rng.choice(WALLS), 0.8)
    trim = mat("ft_trim", "#fbfbf7", 0.6)
    roof = mat("ft_roof_%d" % rng.randrange(len(ROOFS)), rng.choice(ROOFS), 0.7)
    shut = mat("ft_shut_%d" % rng.randrange(len(SHUT)), rng.choice(SHUT), 0.6)
    glass = emit_mat("ft_win", "#ffd98a", 3.2 if night else 0.5)
    box = mat("ft_planter", "#8a4b25", 0.8)
    B.box((x, y, h / 2), (W_, D_, h), wall)
    B.box((x, y, h + 0.3), (W_ + 0.8, D_ + 0.8, 0.6), trim)                           # cornice
    for k in range(3):                                                                   # stepped roof
        sh = 1.0 - k * 0.28
        B.box((x, y, h + 1.1 + k * 1.1), (W_ * sh + 0.6, D_ * sh + 0.6, 1.1), roof)
    for sx in (-1, 1):                                                                   # corner trims
        cx = x + (sx * (W_ / 2 - 0.25) if fy else fx * (D_ / 2 - 0.25))
        cy = y + (fy * (D_ / 2 - 0.25) if fy else sx * (W_ / 2 - 0.25))
        B.box((cx, cy, h / 2), (0.6, 0.6, h), trim)
    # front: door + windows on two floors, with shutters and flower boxes
    def front(u, z, size):                       # u: offset along the front, z: centre height
        if fy:
            return (x + u, y + fy * (D_ / 2 + 0.06), z), (size[0], 0.2, size[1])
        return (x + fx * (W_ / 2 + 0.06), y + u, z), (0.2, size[0], size[1])
    half = (w / 2) - 2.2
    for z, us in ((4.0, (-half, half)), (9.0, (-half, 0.0, half))):
        for u in us:
            if z == 4.0 and abs(u) < 1:
                continue
            p, s = front(u, z, (1.9, 2.5))
            B.box(p, s, glass)
            p2, s2 = front(u, z + 1.45, (2.3, 0.35))
            B.box(p2, s2, trim)                                                          # lintel
            for su in (-1.35, 1.35):                                                     # shutters
                p3, s3 = front(u + su, z, (0.75, 2.6))
                B.box(p3, (s3[0] + (0.15 if fx else 0), s3[1] + (0.15 if fy else 0), s3[2]), shut)
            p4, s4 = front(u, z - 1.6, (2.4, 0.6))
            B.box(p4, (s4[0] + (0.6 if fx else 0), s4[1] + (0.6 if fy else 0), s4[2]), box)  # planter
            for i in range(4):
                fu = u - 0.9 + i * 0.6
                p5, _ = front(fu, z - 1.1, (0.3, 0.3))
                p5 = (p5[0] + fx * 0.3, p5[1] + fy * 0.3, p5[2])
                B.box(p5, (0.38, 0.38, 0.38), mat("ft_fl_%d" % i, FLOWERS[(i + int(abs(x) + abs(y))) % 5], 0.5))
    p, s = front(0.0, 1.9, (2.0, 3.8))
    B.box(p, (s[0] + (0.1 if fx else 0), s[1] + (0.1 if fy else 0), s[2]), mat("ft_door", "#b3261e", 0.6))
    p, s = front(0.0, 4.0, (2.6, 0.3))
    B.box(p, (s[0] + (0.3 if fx else 0), s[1] + (0.3 if fy else 0), s[2]), trim)
    # awning over the door
    p, s = front(0.0, 4.5, (3.0, 0.25))
    B.box((p[0] + fx * 0.5, p[1] + fy * 0.5, p[2]), (3.0 if fy else 1.2, 1.2 if fy else 3.0, 0.25), roof)


def build(rng, lk):
    m = M.materials(lk)
    night = m["night"]
    plane("ft_grass", -400, -400, 400, 400, 0.0, m["grass"])
    G = Batch("ft_ground")
    G.box((0, 0, 0.04), (62, 70, 0.08), S.concrete_mat("ft_plaza", "#5d606b" if night else "#d9d4cc"))
    G.box((0, 0, 0.09), (26, 22, 0.04), S.concrete_mat("ft_tiles", "#7d6c5c" if night else "#e8dcc8"))
    G.build(shadows=False)

    Hs = Batch("ft_town")
    for i, x in enumerate((-22, -11, 0, 11, 22)):                                    # back row (behind actors)
        townhouse(Hs, rng, x, -21.0 - (i % 2) * 1.2, (0, 1), w=10.6, h=12.5 + (i % 3) * 1.6, night=night)
    for sx in (-1, 1):                                                                 # side rows
        for j, y in enumerate((-8, 3, 14, 25)):
            townhouse(Hs, rng, sx * 27.0, y, (-sx, 0), w=10.6, h=12.0 + ((j + (sx > 0)) % 3) * 1.6, night=night)
    for i, x in enumerate((-22, -11, 0, 11, 22)):                                    # far row (behind camera)
        townhouse(Hs, rng, x, 36.0, (0, -1), w=10.6, h=13.0 + (i % 2) * 1.5, night=night)
    Hs.build()

    leaf, trunk = mat("ft_leaf", "#3f9a3a", 0.85), mat("ft_trunk", "#7a4f2c", 0.8)
    T = Batch("ft_trees")
    for (x, y, s) in ((-18, -13, 0.8), (18, -13, 0.85), (-19, 22, 0.9), (19, 24, 0.85)):
        K._round_tree(T, x, y, s, leaf, trunk, rng)
    T.build()

    # streetlamps: black posts, a lantern head that glows warm, and a real point light each
    pole = mat("ft_pole", "#1f2430", 0.45)
    bulb = emit_mat("ft_bulb", "#ffd27a", 9.0 if night else 1.0)
    L = Batch("ft_lamps")
    lamps = [(-13, -12), (13, -12), (-17, 9), (17, 9), (-6, 24), (6, 24)]
    for (x, y) in lamps:
        L.box((x, y, 0.4), (1.0, 1.0, 0.8), pole)
        L.box((x, y, 4.0), (0.32, 0.32, 8.0), pole)
        L.box((x, y, 8.4), (1.1, 1.1, 1.3), bulb)
        L.box((x, y, 9.25), (1.5, 1.5, 0.35), pole)
        L.box((x, y, 7.65), (1.3, 1.3, 0.2), pole)
    L.build()
    if night or lk.get("name") == "dusk":
        try:
            import bpy
            for (x, y) in lamps:
                Lt = bpy.data.lights.new("ft_lamp", "POINT")
                Lt.energy = 900.0
                Lt.color = (1.0, 0.78, 0.48)
                Lt.shadow_soft_size = 0.7
                ob = bpy.data.objects.new("ft_lamp", Lt)
                bpy.context.scene.collection.objects.link(ob)
                ob.location = (x, y, 8.0)
        except Exception:
            pass
        M.fill_lights([(-6, 12, 10, 420), (6, 12, 10, 420), (0, 2, 11, 200)], color=(0.85, 0.8, 1.0))
