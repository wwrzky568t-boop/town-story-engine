"""Bunny + Grinch check: SET=north_pole python bounce/run.py bounce/scenes/bunnytest.py --fps 24 --sheet-only.

Frames: Patrick the bunny (front, side), Patrick with the Santa hat, giant Patrick next to the workshop, the Grinch.
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "tools")]
import anim, shots as C  # noqa

VIEWS = [("bunny", 1.0, 0, 10), ("bunny:hat", 1.0, 0, -20), ("bunny", 4.5, 0, 15)]


def build():
    S = anim.Scene("bunnytest", duration=(len(VIEWS) + 1) / 24, set_name=os.environ.get("SET", "north_pole"))
    for k, (style, sc, yaw, az) in enumerate(VIEWS):
        x, y = (-14.0 + k * 9.0, -2.0) if sc < 2 else (0.0, -12.0)
        keys = [(t / 12.0, x, y, yaw, 0.0, 0.0) for t in range(int(S.duration * 12) + 2)]
        S.props.append(dict(kind="turkey", pos=(x, y, 0.0), yaw=yaw, scale=sc, path=keys, style=style))
        h = 6.0 * sc
        C.shot(S, k / 24, dict(pos=(x, y, 0.0), size=(2.5 * sc, 2.5 * sc, h)), size="wide" if sc > 2 else "medium",
               height="chest", az=az, move="hold")
    g = S.actor("grinch", avatar="grinch", x=16.0, y=2.0, yaw=0)
    g.face(0.0, "smug")
    C.shot(S, len(VIEWS) / 24, g, size="medium", height="chest", az=15, move="hold")
    return S
