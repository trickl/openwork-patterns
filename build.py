"""Generate patterns/ and catalog.json from designs/, measuring each pattern as it goes."""
import json
import math
from concurrent.futures import ProcessPoolExecutor

from shapely.geometry import Point

import openwork as ow
from designs import DESIGNS

W = H = 100
FRAME, THICK = 4, 3


def thinnest(shape):
    """How much can be shaved off the bars, in mm of width, before the panel falls apart."""
    w = .2
    while w < 6 and not shape.buffer(-(w + .1)/2).is_empty and ow.pieces(shape.buffer(-(w + .1)/2)) == 1:
        w += .1
    return round(w, 1)


def largest_ball(shape):
    """Diameter of the largest round thing that drops through any opening."""
    from shapely import maximum_inscribed_circle
    from shapely.geometry import Polygon
    return round(2*max(maximum_inscribed_circle(Polygon(h)).length for p in getattr(shape, "geoms", [shape]) for h in p.interiors), 1)


def recipe(design):
    r = {k: design[k] for k in ("id", "name", "tradition", "kind", "about", "drawn", "adapted", "tags")}
    r["sources"] = [{"title": t, "url": u} for t, u in design["sources"]]
    r["period"] = [round(v, 6) for v in design["period"]]
    r["tile_mm"], r["bar_mm"] = design["tile"], design["bar"]
    r["whole_rows"] = design["rails"]
    key = "holes" if design["holes"] else "strokes"
    r[key] = [[[round(x, 5), round(y, 5)] for x, y in s] for s in design[key]]
    return r


def build(design):
    r = recipe(design)
    shape = ow.panel(r, W, H, frame=FRAME)
    r["measured"] = {
        "panel_mm": [W, H], "pieces": ow.pieces(shape), "openings": sum(len(p.interiors) for p in getattr(shape, "geoms", [shape])),
        "open_percent": round(100*(1 - (shape.area - (W*H - (W-2*FRAME)*(H-2*FRAME)))/((W-2*FRAME)*(H-2*FRAME)))),
        "thinnest_link_mm": thinnest(shape), "largest_ball_mm": largest_ball(shape)}
    out = ow.ROOT / "patterns" / r["id"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "recipe.json").write_text(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")
    (out / "sample.svg").write_text(ow.svg(shape, r["name"]))
    mesh = ow.solid(shape, THICK)
    mesh.export(out / "sample.stl")
    return r, mesh.is_watertight


if __name__ == "__main__":
    with ProcessPoolExecutor(8) as ex:
        done = list(ex.map(build, DESIGNS))
    if len({r["id"] for r, _ in done}) != len(done):
        raise SystemExit("two patterns share an id")
    for r, tight in done:
        m = r["measured"]
        print(f'{r["id"]:30} pieces {m["pieces"]}  open {m["open_percent"]}%  link {m["thinnest_link_mm"]}  ball {m["largest_ball_mm"]}  openings {m["openings"]}  watertight {tight}')
    (ow.ROOT / "catalog.json").write_text(json.dumps({"patterns": [r for r, _ in done]}, ensure_ascii=False, separators=(",", ":")) + "\n")
