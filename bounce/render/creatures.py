"""Bug creatures for the cooties story (2026-11-19): chunky Roblox-style bugs built from bevelled parts.

Styles (all face +y at yaw 0, base at z = 0, kid-sized so `scale` sets the size the same way turkeys do):
  beetle      a kid turned into a beetle: green shell, big cartoon eyes      ("beetle:#ef4444" adds a cap in that colour)
  ladybug     red shell with black dots                                       ("ladybug:sash" adds the mayor's sash)
  firefly     dark body, glowing yellow tail, flapping wings (fly it with "z")
  cootie      the small cootie bug that spreads it (green, big eyes); scale 0.3-0.5 for swarms
  queen       the Cootie Queen: crowned, angry face, purple-spotted, big wings; use scale 3.5-4.5
  dog         a friendly brown dog with floppy ears and a red collar (scale 0.8)
  gatekeeper  the maze's stone giant ("gatekeeper[:reach|:wide][:red]"); use scale 3.5-4.5
  frita       Papa Frita: a happy orange egg mascot with a green sprout, big eyes, a red-and-white striped band and
              teal shoes ("frita:cracked" = the cracked-smile, red-eyed version for the scary turn). ~5.9 tall at 1.
  hare        Patrick: a tall brown hare standing upright, huge staring amber eyes, very long black-tipped ears,
              paws held at the chest ("hare:blink" = eyes shut, "hare:bowtie" = red bow tie, "hare:santa" = Santa hat, "hare:blink+bowtie"). ~7.4 tall at scale 1; use 1.3-1.6 for "taller
              than my dad". Lean / lunge him with a path key's pitch (6th value).

Wing pivots are empties named "bugwing_L/R"; sets.prop() keyframes their flap along the prop's path.
Used through the turkey/creature system: plan beat "turkeys": [{"id": "q", "style": "queen", "scale": 4, ...}].
"""
import math

import proplib

STYLES = ("beetle", "ladybug", "firefly", "cootie", "queen", "dog", "gatekeeper", "frita", "hare")


def _eyes(k, x0, y, z, r=0.32, angry=False):
    for sx in (-1, 1):
        k.sphere(r, (sx * x0, y, z), "#ffffff", scale=(1, 0.55, 1.15), rough=0.3)
        k.sphere(r * 0.48, (sx * x0 * 0.92, y + r * 0.42, z - r * 0.15), "#111111", scale=(1, 0.5, 1), rough=0.2)
        k.sphere(r * 0.14, (sx * x0 * 0.86, y + r * 0.62, z), "#ffffff", rough=0.2)           # catch-light
        if angry:
            k.box((r * 2.2, 0.18, 0.2), (sx * x0, y + 0.05, z + r * 1.25), "#111111", rot=(0, sx * 22, 0), bevel=0.05)


def _legs(k, color, n=3, half_w=1.1, ys=(0.9, 0.0, -0.9), z=0.75, thick=0.22, reach=0.9):
    for sx in (-1, 1):
        for y in ys[:n]:
            k.box((reach, thick, thick), (sx * (half_w + reach / 2 - 0.1), y, z), color, rot=(0, sx * -20, 0), bevel=0.06)
            k.box((thick, thick, z + 0.1), (sx * (half_w + reach - 0.15), y, (z + 0.1) / 2), color, bevel=0.06)


def _antennae(k, x0, y, z, color, tip, length=1.1):
    for sx in (-1, 1):
        k.box((0.1, 0.1, length), (sx * x0, y + 0.25, z + length / 2), color, rot=(-25, sx * 20, 0), bevel=0.03)
        k.sphere(0.16, (sx * (x0 + 0.2), y + 0.55, z + length * 0.95), tip)


def _wings(k, x0, y, z, L, W, color="#dff6ff", emit=0.35, tilt=20):
    """Two wing pivots (bugwing_L / bugwing_R) at the back; each holds a translucent-looking pane + a vein."""
    import bpy
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * x0, y, z)
        piv["side"] = sx
        w = k.sphere(1.0, (0, 0, 0), color, scale=(L / 2, W / 2, 0.05), emit=emit, rough=0.2)   # oval wing
        v = k.box((L * 0.85, 0.08, 0.07), (0, 0, 0), "#7dd3fc", bevel=0.02)                     # vein
        for o in (w, v):
            o.parent = piv
            o.location = (sx * L / 2, -W * 0.3, 0.0 if o is w else 0.05)
            o.rotation_euler = (0, 0, math.radians(sx * -tilt))


def beetle(k, cap=None, shell="#2fa84f", dots=None):
    dark = "#14532d" if not dots else "#111111"
    k.box((2.3, 3.0, 0.6), (0, -0.1, 0.75), "#1f2937", bevel=0.2)                          # belly
    k.sphere(1.45, (0, -0.25, 1.35), shell, scale=(0.95, 1.2, 0.62), rough=0.25)           # shell
    k.box((0.09, 3.2, 0.12), (0, -0.25, 2.25), dark, rot=(0, 0, 0), bevel=0.02)             # wing-case split
    if dots:
        for (x, y) in ((-0.7, 0.4), (0.7, 0.4), (-0.85, -0.7), (0.85, -0.7), (-0.4, -1.5), (0.4, -1.5), (0, 0.9)):
            k.sphere(0.28, (x, y - 0.25, 2.0 - 0.15 * abs(x)), "#111111", scale=(1, 1, 0.45), rough=0.3)
    k.box((1.5, 1.2, 1.15), (0, 1.7, 1.3), "#1f2937", bevel=0.3)                            # head
    _eyes(k, 0.42, 2.25, 1.55, r=0.3)
    k.box((0.5, 0.1, 0.12), (0, 2.32, 0.95), "#111111", bevel=0.03)                         # mouth
    _antennae(k, 0.35, 1.9, 1.85, "#111111", "#111111")
    _legs(k, "#111111", half_w=1.0, ys=(0.8, -0.1, -1.0), z=0.7)
    if cap:                                                                                 # the kid's cap
        k.box((1.3, 1.2, 0.45), (0, 1.65, 2.05), cap, bevel=0.15)
        k.box((1.2, 0.8, 0.12), (0, 2.4, 1.86), cap, bevel=0.04)


def ladybug(k, sash=False):
    beetle(k, shell="#e11d2e", dots=True)
    if sash:
        k.box((0.35, 0.12, 2.6), (0, 0.5, 1.75), "#facc15", rot=(55, 0, 90), bevel=0.04)


def firefly(k):
    k.box((1.3, 1.4, 1.1), (0, 0.4, 1.5), "#3f2a1d", bevel=0.3)                             # thorax
    k.box((1.15, 1.8, 1.0), (0, -1.1, 1.35), "#fde047", emit=3.0, bevel=0.35)               # glowing tail
    k.box((1.1, 1.0, 1.0), (0, 1.5, 1.6), "#1f2937", bevel=0.3)                             # head
    k.box((1.25, 0.5, 0.25), (0, 1.3, 2.15), "#ef4444", bevel=0.08)                         # red head shield
    _eyes(k, 0.32, 2.0, 1.65, r=0.26)
    _antennae(k, 0.25, 1.6, 2.0, "#111111", "#111111", length=1.0)
    _legs(k, "#111111", half_w=0.6, ys=(0.7, 0.2, -0.3), z=0.85, thick=0.16, reach=0.6)
    _wings(k, 0.35, 0.2, 2.1, 2.3, 1.3)


def cootie(k):
    k.sphere(1.0, (0, -0.1, 1.15), "#5fd13f", scale=(1.0, 1.2, 0.85), rough=0.4)            # round body
    for (x, y, z) in ((-0.55, -0.6, 1.7), (0.6, -0.2, 1.8), (0.0, -1.1, 1.3), (0.7, -0.9, 1.1)):
        k.sphere(0.22, (x, y, z), "#3c9a2a", scale=(1, 1, 0.5), rough=0.4)
    k.sphere(0.75, (0, 1.05, 1.4), "#7ee05a", rough=0.4)                                     # head
    _eyes(k, 0.3, 1.62, 1.55, r=0.3)
    k.box((0.45, 0.1, 0.1), (0, 1.78, 1.05), "#14532d", bevel=0.03)
    _antennae(k, 0.3, 1.05, 2.0, "#14532d", "#a3e635", length=0.9)
    _legs(k, "#14532d", half_w=0.85, ys=(0.6, -0.1, -0.8), z=0.6, thick=0.17, reach=0.7)


def queen(k):
    body, spot, dark = "#4fbf35", "#7c3aed", "#14532d"
    k.sphere(1.3, (0, -1.4, 1.5), body, scale=(1.0, 1.35, 0.8), rough=0.35)                 # abdomen
    k.box((2.1, 1.6, 1.6), (0, 0.4, 1.7), body, bevel=0.4)                                   # thorax
    for (x, y, z) in ((-0.7, -1.2, 2.3), (0.75, -1.8, 2.1), (0.1, -2.5, 1.8), (-0.9, -2.2, 1.3), (0.9, -0.7, 2.2)):
        k.sphere(0.3, (x, y, z), spot, scale=(1, 1, 0.5), rough=0.3)
    k.box((2.0, 1.7, 1.7), (0, 1.75, 2.35), "#5fd13f", bevel=0.45)                           # big head
    _eyes(k, 0.48, 2.6, 2.55, r=0.38, angry=True)
    k.box((1.0, 0.12, 0.2), (0, 2.66, 1.85), "#111111", bevel=0.04)                          # frown
    for sx in (-1, 1):                                                                       # mandibles
        k.box((0.25, 0.8, 0.25), (sx * 0.45, 2.75, 1.55), dark, rot=(0, 0, sx * 25), bevel=0.08)
    gold = "#facc15"
    k.box((1.5, 1.2, 0.3), (0, 1.75, 3.35), gold, bevel=0.08)                                # crown band
    for i, x in enumerate((-0.55, 0.0, 0.55)):
        k.cyl(0.22, 0.6, (x, 1.75 + (0.35 if i == 1 else 0.0), 3.75), gold, r2=0.02, sides=4, bevel=0.0)
        k.sphere(0.1, (x, 2.3, 3.4), ("#ef4444", "#3b82f6", "#ef4444")[i])
    _antennae(k, 0.55, 1.75, 3.3, dark, "#a3e635", length=1.3)
    _legs(k, dark, half_w=1.0, ys=(0.9, 0.0, -0.9), z=1.0, thick=0.3, reach=1.2)
    _wings(k, 0.6, -0.2, 2.6, 3.2, 1.8, color="#e9d5ff", emit=0.4, tilt=25)


def dog(k, coat="#c58a50"):
    k.box((1.3, 2.6, 1.2), (0, 0, 1.55), coat, bevel=0.3)                                  # body
    k.box((1.15, 1.1, 1.05), (0, 1.55, 2.35), coat, bevel=0.3)                             # head
    k.box((0.7, 0.7, 0.5), (0, 2.25, 2.15), "#e8c79c", bevel=0.18)                         # snout
    k.sphere(0.16, (0, 2.62, 2.3), "#111111", rough=0.3)                                   # nose
    k.box((0.4, 0.04, 0.12), (0, 2.6, 1.98), "#7f1d1d", bevel=0.03)                        # mouth
    k.box((0.3, 0.15, 0.32), (0, 2.5, 1.8), "#f472b6", bevel=0.08)                         # tongue
    for sx in (-1, 1):
        k.sphere(0.13, (sx * 0.3, 2.1, 2.6), "#111111", rough=0.2)                         # eyes
        k.sphere(0.04, (sx * 0.27, 2.21, 2.65), "#ffffff", rough=0.2)
        k.box((0.3, 0.45, 0.7), (sx * 0.62, 1.4, 2.5), "#7c4a24", rot=(0, sx * -15, 0), bevel=0.1)   # floppy ears
        for y in (0.9, -0.9):
            k.box((0.38, 0.38, 1.0), (sx * 0.4, y, 0.5), coat, bevel=0.1)                  # legs
            k.box((0.42, 0.5, 0.18), (sx * 0.4, y + 0.08, 0.09), "#e8c79c", bevel=0.06)    # paws
    k.box((0.22, 0.9, 0.22), (0, -1.6, 2.2), coat, rot=(-40, 0, 0), bevel=0.08)            # tail
    k.box((1.2, 0.2, 0.25), (0, 1.0, 2.0), "#ef4444", bevel=0.06)                          # collar


def gatekeeper(k, pose="down", red=False):
    """The maze's Gatekeeper (2026-11-20): a hunched stone giant, mossy, heavy brow, glowing eyes (cyan, or red when
    it hunts), a big nose (it sniffs) and arms so long the fists hang by its ankles. Kid-sized like the other
    creatures: about 7.3 tall at scale 1, so scale 3.5-4.5 makes it 26-33 studs (the maze walls are 36).
    pose: "down" (arms hanging), "reach" (both arms straight forward, hands open), "wide" (arms out to the sides,
    wall to wall). Build variants and swap them with show/hide to change pose or eye colour."""
    import bpy
    st, st2, moss = "#a2a6aa", "#b3b6b8", "#4f9a3f"
    eye = "#ff2a2a" if red else "#5ef2ff"
    dark = eye                                                         # cracks glow with the eyes (reads at night)
    for sx in (-1, 1):                                                                    # legs + feet
        k.box((1.2, 1.3, 2.4), (sx * 0.8, -0.1, 1.3), st, rough=0.9, bevel=0.12)
        k.box((1.5, 1.9, 0.6), (sx * 0.8, 0.15, 0.3), st2, rough=0.9, bevel=0.12)
        k.box((0.7, 0.12, 0.07), (sx * 0.8, 0.56, 1.6), dark, emit=2.5, rough=0.9, bevel=0.0)       # knee crack
    k.box((2.9, 1.5, 0.9), (0, -0.1, 2.9), st2, rough=0.9, bevel=0.15)                   # hips
    k.box((3.8, 2.1, 2.9), (0, 0.1, 4.7), st, rot=(10, 0, 0), rough=0.9, bevel=0.2)       # hunched torso
    k.box((1.6, 0.12, 0.08), (0.6, 1.2, 4.2), dark, rot=(10, 0, 20), emit=2.5, rough=0.9, bevel=0.0)    # cracks
    k.box((0.08, 0.12, 1.0), (-0.9, 1.2, 5.2), dark, rot=(10, 12, 0), emit=2.5, rough=0.9, bevel=0.0)
    for sx in (-1, 1):                                                                    # mossy shoulders
        k.box((1.5, 1.9, 0.5), (sx * 1.6, 0.0, 6.25), moss, rough=0.95, bevel=0.15)
    k.box((2.2, 2.0, 1.8), (0, 0.75, 6.8), st2, rough=0.9, bevel=0.2)                     # head
    k.box((2.4, 0.7, 0.55), (0, 1.75, 7.35), st, rough=0.9, bevel=0.12)                   # heavy brow
    for sx in (-1, 1):
        k.box((0.6, 0.12, 0.3), (sx * 0.5, 1.78, 6.95), eye, emit=9.0, rough=0.4, bevel=0.03)   # glowing eyes
    k.box((0.55, 0.7, 0.75), (0, 1.95, 6.55), st, rough=0.9, bevel=0.12)                  # big nose
    k.box((1.3, 0.12, 0.14), (0, 1.77, 6.0), "#2b2f36", rough=0.9, bevel=0.0)                  # stone mouth slit
    k.box((1.2, 1.4, 0.4), (0.2, 0.6, 7.85), moss, rough=0.95, bevel=0.12)                # moss on its head
    for sx, nm in ((-1, "L"), (1, "R")):                                                  # long arms on pivots
        piv = bpy.data.objects.new("gk_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 2.35, 0.2, 6.0)
        parts = [k.box((1.1, 1.1, 2.8), (0, 0, -1.4), st, rough=0.9, bevel=0.12),        # upper arm
                 k.box((1.2, 1.2, 2.6), (0, 0.05, -4.0), st2, rough=0.9, bevel=0.12),     # forearm
                 k.box((1.6, 1.4, 1.3), (0, 0.1, -5.9), st, rough=0.9, bevel=0.15),       # big hand
                 k.box((0.35, 0.4, 0.8), (-0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),  # fingers
                 k.box((0.35, 0.4, 0.8), (0.0, 0.6, -6.75), st2, rough=0.9, bevel=0.06),
                 k.box((0.35, 0.4, 0.8), (0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),
                 k.box((0.6, 0.12, 0.07), (0.1, 0.6, -2.6), dark, emit=2.5, rough=0.9, bevel=0.0)]    # elbow crack
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        if pose == "reach":
            piv.rotation_euler = (math.radians(95), 0, math.radians(sx * 6))
        elif pose == "wide":
            piv.rotation_euler = (math.radians(-15), math.radians(sx * 95), 0)
        else:
            piv.rotation_euler = (math.radians(6), math.radians(sx * 6), 0)


def frita(k, cracked=False):
    """Papa Frita (2026-12-18): an orange egg mascot, kid-sized (~5.9 tall at scale 1). Faces +y. The cracked
    version has angry brows, red glowing pupils, a jagged grin and dark cracks over the shell."""
    skin, dark = "#ec8f2c", "#7a3d0e"
    k.sphere(1.0, (0, 0, 3.4), skin, scale=(1.45, 1.3, 1.9), rough=0.45)                      # egg body
    # sprout
    k.cyl(0.09, 0.7, (0, 0, 5.55), "#3fae2a", rough=0.5)
    for sx in (-1, 1):
        leaf = k.sphere(0.42, (sx * 0.33, 0, 5.95), "#58d93a", scale=(1.0, 0.35, 0.55), rough=0.45)
        leaf.rotation_euler = (0, math.radians(sx * -28), 0)
    # eyes: big whites, brown iris (red + glowing when cracked), black pupil, catch-light
    iris = "#c81e1e" if cracked else "#8a2d12"
    for sx in (-1, 1):
        k.sphere(0.44, (sx * 0.5, 1.02, 4.2), "#ffffff", scale=(1, 0.55, 1.15), rough=0.3)
        k.sphere(0.27, (sx * 0.46, 1.22, 4.12), iris, scale=(1, 0.5, 1), rough=0.2, emit=2.5 if cracked else 0.0)
        k.sphere(0.14, (sx * 0.45, 1.31, 4.1), "#120806", scale=(1, 0.5, 1), rough=0.2)
        k.sphere(0.07, (sx * 0.4, 1.36, 4.24), "#ffffff", rough=0.2)
        k.box((0.6, 0.16, 0.16), (sx * 0.52, 1.1, 4.8 if not cracked else 4.68), "#6b2a0c",
              rot=(0, sx * (10 if not cracked else -28), 0), bevel=0.05)                           # brows
        k.sphere(0.24, (sx * 0.95, 1.0, 3.55), "#ff7a7a", scale=(1, 0.35, 0.7), rough=0.6)      # cheeks
    # mouth: wide open smile (dark), teeth on top, pink tongue
    if not cracked:
        k.sphere(0.5, (0, 1.15, 3.35), "#4a0d10", scale=(1.25, 0.35, 0.7), rough=0.5)
        k.box((0.95, 0.14, 0.16), (0, 1.33, 3.62), "#ffffff", bevel=0.04)
        k.sphere(0.28, (0, 1.3, 3.12), "#f0607a", scale=(1.2, 0.4, 0.6), rough=0.5)
    else:                                                                    # jagged grin + cracks over the shell
        k.sphere(0.5, (0, 1.15, 3.3), "#1a0405", scale=(1.45, 0.35, 0.6), rough=0.5)
        for i, x in enumerate((-0.5, -0.25, 0.0, 0.25, 0.5)):
            k.box((0.16, 0.14, 0.24), (x, 1.36, 3.55 if i % 2 == 0 else 3.08), "#fff7e0",
                  rot=(0, 45, 0), bevel=0.02)
        for (x, z, rz, L) in ((0.35, 4.75, 60, 0.7), (0.62, 4.45, -30, 0.55), (-0.85, 3.0, 70, 0.6),
                              (-0.6, 2.7, -40, 0.5), (0.9, 2.95, 20, 0.5)):
            k.box((L, 0.08, 0.07), (x, 1.12 if abs(x) < 0.7 else 0.95, z), "#2a0c02", rot=(0, rz, 0), bevel=0.0)
    # striped band around the lower body (red / white / red / white / red)
    for i, z in enumerate((2.05, 2.25, 2.45, 2.65, 2.85)):
        u = (z - 3.4) / 1.9
        rr = 1.0 * math.sqrt(max(0.0, 1 - u * u)) + 0.08
        b = k.cyl(rr, 0.2, (0, 0, z), "#e0262b" if i % 2 == 0 else "#fbfbf7", rough=0.7)
        b.scale = (1.45, 1.3, 1.0)
    k.box((0.22, 0.12, 0.6), (0.5, 1.25, 1.95), "#e0262b", rot=(0, -8, 0), bevel=0.04)             # band tail
    # legs + teal shoes
    for sx in (-1, 1):
        k.cyl(0.14, 1.35, (sx * 0.5, 0, 1.0), skin, rough=0.5)
        k.box((0.62, 0.95, 0.42), (sx * 0.55, 0.18, 0.26), "#18b5b0", bevel=0.18)
        k.box((0.66, 1.0, 0.12), (sx * 0.55, 0.18, 0.06), "#f5f5f5", bevel=0.04)
    # arms out to the sides with white gloves
    for sx in (-1, 1):
        k.cyl(0.12, 1.3, (sx * 1.85, 0.1, 3.0), skin, rot=(0, sx * 65, 0), rough=0.5)
        k.sphere(0.3, (sx * 2.45, 0.12, 2.7), "#ffffff", scale=(1, 0.8, 1.1), rough=0.4)


def hare(k, blink=False, bowtie=False, santa=False):
    """Patrick the giant staring hare (2026-12-18). Upright on his hind legs, faces +y, ~7.4 tall at scale 1."""
    fur, dark, belly, pink, tip = "#9c7651", "#6a4d31", "#eee3cf", "#e8a3a0", "#1d1712"
    k.sphere(1.0, (0, 0, 2.7), fur, scale=(1.15, 1.0, 1.75), rough=0.8)                     # tall body
    k.sphere(0.9, (0, 0.32, 2.45), belly, scale=(0.95, 0.75, 1.45), rough=0.8)              # pale belly
    k.sphere(0.95, (0, 0.05, 4.35), fur, scale=(0.9, 0.85, 0.75), rough=0.8)                # chest / neck
    for sx in (-1, 1):
        k.sphere(0.85, (sx * 0.75, -0.1, 1.2), fur, scale=(0.75, 1.3, 1.0), rough=0.8)      # haunches
        k.box((0.55, 1.9, 0.38), (sx * 0.62, 0.55, 0.2), dark, bevel=0.15)                  # long hind feet
        k.box((0.5, 0.35, 0.3), (sx * 0.62, 1.45, 0.17), belly, bevel=0.12)                 # pale toes
        k.cyl(0.17, 1.2, (sx * 0.42, 0.75, 3.55), fur, rot=(35, 0, 0), rough=0.8)           # front legs, held up
        k.sphere(0.24, (sx * 0.38, 1.05, 3.05), belly, scale=(1, 1, 0.8), rough=0.8)        # paws at the chest
    # head: round, with a snout, pink nose and whiskers
    k.sphere(1.0, (0, 0.25, 5.55), fur, scale=(0.95, 1.0, 0.88), rough=0.8)
    k.sphere(0.48, (0, 1.05, 5.2), belly, scale=(1.0, 0.75, 0.75), rough=0.8)               # muzzle
    k.sphere(0.15, (0, 1.4, 5.38), pink, scale=(1.3, 0.8, 0.9), rough=0.4)                  # nose
    k.box((0.06, 0.06, 0.22), (0, 1.38, 5.1), dark)                                         # mouth line
    for sx in (-1, 1):
        for dz, rz in ((0.05, 8), (-0.08, -6)):
            k.box((1.1, 0.03, 0.03), (sx * 0.65, 1.25, 5.25 + dz), "#f5f0e6", rot=(0, sx * rz, 0))   # whiskers
    # the eyes: huge, amber, staring (or shut)
    for sx in (-1, 1):
        ex, ey, ez = sx * 0.55, 0.95, 5.78
        k.sphere(0.39, (ex, ey - 0.03, ez), "#3a2816", scale=(1.0, 0.55, 1.06), rough=0.5)          # thin dark rim
        if not blink:
            k.sphere(0.36, (ex, ey + 0.02, ez), "#d99a2b", scale=(1, 0.55, 1.05), rough=0.25)      # amber iris
            k.sphere(0.21, (ex, ey + 0.12, ez), "#0c0806", scale=(1, 0.5, 1.05), rough=0.15)       # pupil
            k.sphere(0.075, (ex - sx * 0.08, ey + 0.2, ez + 0.13), "#ffffff", rough=0.1)           # catch-light
        else:
            k.sphere(0.37, (ex, ey + 0.02, ez), fur, scale=(1, 0.55, 1.05), rough=0.8)             # lid
            k.box((0.6, 0.06, 0.07), (ex, ey + 0.22, ez - 0.03), "#2a1d12", rot=(0, sx * -8, 0))   # lash line
    # very long ears, a little apart, black tips, pink insides
    for sx in (-1, 1):
        rot = (math.radians(-6), math.radians(sx * 12), 0)
        for o in (k.sphere(1.0, (sx * 0.62, 0.05, 7.55), fur, scale=(0.36, 0.16, 1.85), rough=0.8),
                  k.sphere(1.0, (sx * 0.62, 0.17, 7.45), pink, scale=(0.22, 0.08, 1.45), rough=0.6),
                  k.sphere(1.0, (sx * 0.95, 0.03, 9.0), tip, scale=(0.3, 0.16, 0.55), rough=0.8)):
            o.rotation_euler = rot
    if bowtie:                                             # Patrick the assistant: a red bow tie
        for sx in (-1, 1):
            k.box((0.55, 0.2, 0.45), (sx * 0.32, 0.95, 4.65), "#dc2626", rot=(0, sx * 12, 0), bevel=0.08)
        k.box((0.22, 0.24, 0.24), (0, 1.0, 4.65), "#b91c1c", bevel=0.06)
    if santa:                                              # a Santa hat between the ears, white fluff, pompom
        k.cyl(0.95, 0.35, (0, 0.2, 6.3), "#ffffff", rough=0.9)
        k.cyl(0.85, 1.3, (0, 0.1, 6.95), "#dc2626", r2=0.15, rot=(-18, 0, 0), rough=0.6)
        k.sphere(0.28, (0, -0.25, 7.65), "#ffffff", rough=0.9)


def build(style_spec, loc=(0, 0, 0), yaw=0.0, scale=1.0):
    style, _, arg = str(style_spec).partition(":")
    k = proplib.Kit("bug_" + style)
    if style == "beetle":
        beetle(k, cap=arg or None)
    elif style == "ladybug":
        ladybug(k, sash=(arg == "sash"))
    elif style == "firefly":
        firefly(k)
    elif style == "cootie":
        cootie(k)
    elif style == "queen":
        queen(k)
    elif style == "dog":
        dog(k)
    elif style == "gatekeeper":                      # "gatekeeper", "gatekeeper:reach", "gatekeeper:wide:red"
        opts = arg.split(":") if arg else []
        gatekeeper(k, pose=next((o for o in opts if o in ("down", "reach", "wide")), "down"), red="red" in opts)
    elif style == "frita":                           # "frita" or "frita:cracked"
        frita(k, cracked=(arg == "cracked"))
    elif style == "hare":                            # "hare" or "hare:blink"
        hare(k, blink="blink" in arg.split("+"), bowtie="bowtie" in arg.split("+"), santa="santa" in arg.split("+"))
    else:
        raise ValueError("unknown creature style %r" % style_spec)
    k.root.location = loc
    k.root.rotation_euler = (0, 0, math.radians(yaw))
    k.root.scale = (scale, scale, scale)
    return k.root


def is_bug(style_spec):
    return str(style_spec).partition(":")[0] in STYLES
