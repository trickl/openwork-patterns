"""The patterns, one file for each tradition. Each is one rectangular repeat, drawn as centre-lines
(or, for a few, as holes). Lengths are in tile units: `period` tiles make a repeat, and `tile` mm is
one unit. Everything published is generated from here by build.py; edit here, never in patterns/.
"""
from importlib import import_module

ORDER = ["roman", "gothic", "greek", "celtic", "islamic", "japanese", "chinese", "ironwork", "modern"]


def _load():
    out = []
    for name in ORDER:
        try:
            out += import_module(f"designs.{name}").DESIGNS
        except ModuleNotFoundError:
            pass
    return out


DESIGNS = _load()
