"""Channel profile picture (2026-12-18): Patrick the staring hare in the middle, the main kid in front pointing at
the camera, Papa Frita and the mayor pigeon at the sides. Square frame.
    python bounce/run.py bounce/scenes/pfp.py --fps 24 --res 1080x1080 --samples 64 --frames 1-1 --sheet-only
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A  # noqa


def build():
    S = anim.Scene("pfp", duration=0.5, set_name=os.environ.get("SET", "park"))
    S.look = os.environ.get("LOOK", "day")
    kid = S.actor("red", avatar="red", x=2.3, y=3.6, yaw=-22)
    A.pose(kid, 0.0, "shrug", face="shock", dur=1 / 24)
    still = lambda x, y, yaw, z=0.0: [(0.0, x, y, yaw, z, 0.0), (1.0, x, y, yaw, z, 0.0)]
    for x, y, yaw, sc, style in ((0.0, 1.4, 0, 1.0, "hare"), (-2.7, 3.0, 22, 0.62, "frita"),
                                 (-0.9, 4.5, 12, 0.7, "pigeon:sash+tophat")):
        S.props.append(dict(kind="turkey", pos=(x, y, 0.0), yaw=yaw, scale=sc, path=still(x, y, yaw),
                            style=style, vis=[[0.0, True]]))
    group = dict(pos=(0.0, 2.8, 1.8), size=(6.4, 3.0, 6.6))
    C.shot(S, 0.0, group, size="medium", height=os.environ.get("H", "ground"), az=float(os.environ.get("AZ", 0)), move="hold")
    return S
