"""birthday_room: the dining room with a clear table (no Thanksgiving feast), for birthday cakes and parties.

Same room, seats and table top as dining_room (metadata in birthday_room.json).
"""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("setlib_dining_room_base",
                                               os.path.join(os.path.dirname(os.path.abspath(__file__)), "dining_room.py"))
_dr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_dr)


def build(rng, lk):
    _dr.FEAST = False
    _dr.build(rng, lk)
