"""Papa Frita check (2026-12-18): python bounce/run.py bounce/scenes/fritatest.py --fps 24 --sheet-only
-> stills: Papa Frita happy (medium, front), cracked (close), and a kid bowing to him (side). SET=maze_gate, night.
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A  # noqa

SC = float(os.environ.get("SC", 1.0))
STYLES = ["frita", "frita:cracked", "frita"]


def build():
    n = len(STYLES)
    S = anim.Scene("fritatest", duration=n / 24 + 0.6, set_name=os.environ.get("SET", "maze_gate"))
    S.look = os.environ.get("LOOK", "night")
    kid = S.actor("red", avatar="red", x=3.0, y=2.0, yaw=90)
    A.pose(kid, 0.0, "bow", dur=1 / 24)
    for k, style in enumerate(STYLES):
        t0, t1 = k / 24, (k + 1) / 24 - 1e-3
        vis = [[0.0, k == 0]] + ([[t0, True]] if k else []) + [[t1 + 1e-4, False]]
        keys = [(0.0, -1.5, 0.0, 0.0, 0.0, 0.0), (S.duration + 0.1, -1.5, 0.0, 0.0, 0.0, 0.0)]
        S.props.append(dict(kind="turkey", pos=(-1.5, 0.0, 0.0), yaw=0.0, scale=SC, path=keys, style=style, vis=vis))
    body = dict(pos=(-1.5, 0.0, 3.0 * SC), size=(5.0 * SC, 2.6 * SC, 6.0 * SC))
    face = dict(pos=(-1.5, 1.0 * SC, 4.0 * SC), size=(3.0 * SC, 2.0 * SC, 3.0 * SC))
    both = dict(pos=(0.5, 1.0, 3.0), size=(9.0, 4.0, 6.0))
    C.shot(S, 0 / 24, body, size="medium", height="chest", az=0, move="hold")
    C.shot(S, 1 / 24, face, size="medium", height="chest", az=0, move="hold")
    C.shot(S, 2 / 24, both, size="medium", height="chest", az=35, move="hold")
    return S
