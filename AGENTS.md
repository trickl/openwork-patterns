# Using these patterns

Someone has given you a pattern's id, such as `japanese-asanoha`. All patterns, with what each is and
how open it is, are in `catalog.json`; one pattern is `patterns/<id>/recipe.json`.

**Easiest:** clone the repository, `pip install -r requirements.txt`, then

    python openwork.py render japanese-asanoha --width 120 --height 80 --tile 28 --bar 1.8 --thickness 3 -o panel.stl

`.svg` works too. It prints whether the result is one piece. From Python, `openwork.panel(openwork.load(id), ...)`
returns a shapely polygon you can clip to any outline, and `openwork.solid` extrudes it.

**In another tool** (OpenSCAD, FreeCAD, CadQuery), draw it from the recipe:

- `period` is the size of one rectangular repeat, in tiles. Multiply every coordinate by the tile size in mm.
- `strokes` are centre-lines as lists of points. Repeat them across the area, one extra repeat past each
  edge (lines may run outside their own repeat), then thicken each line to the bar width with round ends and
  join them all. Clip to the opening and add a frame.
- `holes`, in the one or two patterns that have them, are outlines to cut out instead. `bar_mm` is the
  thinnest bar at `tile_mm`; to thicken it, shrink the holes.
- `drawn` says in words how it is constructed, if you would rather build it exactly from arcs and lines.

**Rules that keep it printable**

- Scale the tile, never the finished mesh: scaling an STL changes the bar width as well.
- Do not stretch one direction only. If whole repeats do not fit, change the tile or cut the pattern at the
  frame. Patterns with `whole_rows` may stretch upwards so that their rails stay whole.
- Always include a frame or solid border. Patterns cut at an edge rely on it.
- Check the result is one connected piece. `adapted` warns where parts are held at one end only.
- Bars: 1.2 mm or more for a 0.4 mm nozzle, and 2 mm or more for anything handled or loaded.
- Nothing here has been strength-tested. Do not use it for guards or balustrades people rely on.
