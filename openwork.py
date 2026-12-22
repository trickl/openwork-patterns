"""Turn a recipe into a framed panel: SVG, STL or a shapely polygon, at any size.

  python openwork.py list
  python openwork.py render japanese-asanoha --width 120 --height 80 --thickness 3 -o panel.stl

A recipe (patterns/<id>/recipe.json) holds one rectangular repeat, `period` tiles in size, as
`strokes` (centre-lines to thicken to the bar width) or `holes` (openings to cut out).
"""
import argparse
import json
import pathlib

from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).parent


def load(pattern_id):
    return json.loads((ROOT / "patterns" / pattern_id / "recipe.json").read_text())


def fitted(period, tile, iw, ih, whole_rows=False):
    """Tile sizes (sx, sy) and the offset up, so whole repeats span the panel. The tile may change
    size by a quarter, but its proportions by at most 4%: past that, rows are cut, evenly.
    Patterns with rails (`whole_rows`) are never cut; they stretch instead."""
    px, py = period
    best = None
    for nx in range(1, int(iw/(px*tile)*1.4) + 2):
        sx = iw/(nx*px)
        if abs(sx/tile - 1) > .25 and best:
            continue
        ny = max(1, round(ih/(py*sx)))
        sy = ih/(ny*py)
        cost = 4*abs(sy/sx - 1) + abs(sx/tile - 1)
        if best is None or cost < best[0]:
            best = (cost, sx, sy)
    _, sx, sy = best
    if whole_rows or abs(sy/sx - 1) <= .04:
        return sx, sy, 0
    return sx, sx, (ih % (py*sx))/2


def panel(recipe, width=100, height=100, tile=None, bar=None, frame=4, fit=True):
    """The panel as a polygon, its corner at 0,0. With `fit`, the tile is adjusted so that whole
    repeats fill the frame (see fitted). Bars keep their width whatever the tile."""
    tile, bar = tile or recipe["tile_mm"], bar or recipe["bar_mm"]
    px, py = recipe["period"]
    iw, ih = width - 2*frame, height - 2*frame
    if min(iw, ih) <= 0:
        raise ValueError("the frame leaves no room for a pattern")
    sx, sy, up = fitted((px, py), tile, iw, ih, recipe.get("whole_rows")) if fit else (tile, tile, 0)
    outer, inner = box(0, 0, width, height), box(frame, frame, width-frame, height-frame)
    items = recipe.get("strokes") or recipe["holes"]
    place = lambda pts, i, j: [(frame + (x + i*px)*sx, frame + up + (y + j*py)*sy) for x, y in pts]
    cols, rows = range(-1, int(iw/(px*sx)) + 2), range(-1, int(ih/(py*sy)) + 2)
    if recipe.get("strokes"):
        bars = unary_union([LineString(place(s, i, j)).buffer(bar/2, quad_segs=6) for i in cols for j in rows for s in items])
        shape = unary_union([bars.intersection(outer), outer.difference(inner)])
    else:
        grow = (recipe["bar_mm"]*sx/recipe["tile_mm"] - bar)/2
        holes = unary_union([Polygon(place(h, i, j)).buffer(grow, join_style="mitre") for i in cols for j in rows for h in items])
        shape = outer.difference(holes.intersection(inner))
    shape = shape.buffer(.2).buffer(-.2)               # close gaps too fine to print
    shape = tidy(shape.simplify(.02).intersection(outer))
    return shape.buffer(-.03).buffer(.03, join_style="mitre").simplify(.01)  # part openings that touch at a point


def tidy(shape, smallest_hole=1.0):
    """Fill openings too small to print."""
    parts = getattr(shape, "geoms", [shape])
    return unary_union([Polygon(p.exterior, [h for h in p.interiors if Polygon(h).area >= smallest_hole]) for p in parts])


def pieces(shape):
    return len(getattr(shape, "geoms", [shape]))


def svg(shape, title=""):
    x0, y0, x1, y1 = shape.bounds
    ring = lambda r: "M" + "L".join(f"{x - x0:.2f} {y1 - y:.2f}" for x, y in r.coords[:-1]) + "Z"
    d = "".join(ring(r) for p in getattr(shape, "geoms", [shape]) for r in (p.exterior, *p.interiors))
    w, h = x1 - x0, y1 - y0
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}mm" height="{h:g}mm" viewBox="0 0 {w:g} {h:g}">'
            f'<title>{title}</title><path fill-rule="evenodd" d="{d}"/></svg>\n')


def solid(shape, thickness=3):
    """Extrude to a watertight mesh. The quick triangulation can skip points on nearly straight runs
    and leave cracks; the slower one uses every point."""
    import numpy as np
    import trimesh
    from shapely import constrained_delaunay_triangles, get_coordinates

    def exact(p):
        corners = get_coordinates(constrained_delaunay_triangles(p).geoms).reshape(-1, 4, 2)[:, :3]
        points, faces = np.unique(corners.reshape(-1, 2), axis=0, return_inverse=True)
        faces = faces.reshape(-1, 3)
        u, v = points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]]
        clockwise = u[:, 0]*v[:, 1] - u[:, 1]*v[:, 0] < 0
        faces[clockwise] = faces[clockwise][:, ::-1]
        return trimesh.creation.extrude_triangulation(points, faces, thickness)

    parts = getattr(shape, "geoms", [shape])
    for make in (lambda p: trimesh.creation.extrude_polygon(p, thickness), exact):
        mesh = trimesh.util.concatenate([make(p) for p in parts])
        if mesh.is_watertight:
            return mesh
    raise ValueError("could not make a watertight solid")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    r = sub.add_parser("render")
    r.add_argument("id")
    for name, default in (("width", 100), ("height", 100), ("tile", None), ("bar", None), ("frame", 4), ("thickness", 3)):
        r.add_argument("--" + name, type=float, default=default, help="mm")
    r.add_argument("--no-fit", action="store_true", help="keep the tile exact and cut it at the frame")
    r.add_argument("-o", "--output", required=True, help=".svg or .stl")
    a = ap.parse_args()
    if a.cmd == "list":
        for p in json.loads((ROOT / "catalog.json").read_text())["patterns"]:
            print(f'{p["id"]:30} {p["tradition"]:10} {p["name"]}')
        return
    recipe = load(a.id)
    shape = panel(recipe, a.width, a.height, a.tile, a.bar, a.frame, not a.no_fit)
    if a.output.lower().endswith(".svg"):
        pathlib.Path(a.output).write_text(svg(shape, recipe["name"]))
    elif a.output.lower().endswith(".stl"):
        solid(shape, a.thickness).export(a.output)
    else:
        ap.error("output must end in .svg or .stl")
    n = pieces(shape)
    print(f"{a.output}: {a.width:g} x {a.height:g} mm, " + ("one piece" if n == 1 else f"WARNING: {n} separate pieces, use wider bars or a larger tile"))


if __name__ == "__main__":
    main()
