"""Chinese: window lattices, close to those in the 1631 garden manual Yuanye."""
from math import cos, pi, radians, sin, sqrt

from geometry import *  # noqa: F403
from geometry import S3
from designs.base import *  # noqa: F403
from designs.base import d

YUANYE = wiki("The Craft of Gardens (Yuanye), 1631", "Yuanye")
LATTICE = wiki("Chinese garden")


def cracks(n, seed, sx=1.0):
    """Cell edges round scattered points that repeat with the tile, so the cracks join up."""
    import random
    from shapely.geometry import MultiPoint, Point, box
    from shapely.ops import voronoi_diagram
    rnd, pts = random.Random(seed), []
    gap = lambda a, b: min(sqrt((a[0]-b[0]+i)**2 + (a[1]-b[1]+j)**2) for i in (-1, 0, 1) for j in (-1, 0, 1))
    for _ in range(n):                                   # each new point is the farthest of many tries
        pts.append(max(((rnd.random(), rnd.random()) for _ in range(12)), key=lambda q: min([gap(q, p) for p in pts] or [1])))
    many = MultiPoint([(x + i, y + j) for x, y in pts for i in (-1, 0, 1) for j in (-1, 0, 1)])
    cells = voronoi_diagram(many, box(-1, -1, 2, 2)).geoms
    edges = {}
    for c in cells:
        ring = [(round(x, 5), round(y, 5)) for x, y in c.exterior.coords]
        for a, b in zip(ring, ring[1:]):
            m = ((a[0]+b[0])/2, (a[1]+b[1])/2)
            if 0 <= m[0] < 1 and 0 <= m[1] < 1:
                edges[tuple(sorted((a, b)))] = [a, b]
    return list(edges.values()), pts


def plum():
    from shapely.geometry import LineString, Polygon
    from shapely.ops import unary_union
    e, _ = cracks(11, 5)
    ends = sorted({(round(x, 3), round(y, 3)) for s in e for x, y in s if .1 < x < .9 and .1 < y < .9})
    gap = lambda a, b: sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)
    one = min(ends, key=lambda p: gap(p, (.25, .3)))
    spots = [one, min(ends, key=lambda p: gap(p, (.7, .62)))]
    flower = lambda x, y: foils(5, x, y, .085, .062)
    discs = unary_union([Polygon([q for s in flower(*p) for q in s]) for p in spots])
    o = []
    for s in e:
        g = LineString(s).difference(discs)
        o += [list(p.coords) for p in getattr(g, "geoms", [g]) if p.length > 1e-3]
    return o + flower(*spots[0]) + flower(*spots[1])


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]


def begonia():
    o = foils(4, .5, .5, .2, .2, 45)
    return o + [[(.217, .5), (0, .5)], [(.783, .5), (1, .5)], [(.5, .217), (.5, 0)], [(.5, .783), (.5, 1)], circle(0, 0, .16)] + [[(0, .16), (0, .84)], [(.16, 0), (.84, 0)]]


def herringbone():
    """Bricks 0.5 x 0.25 laid upright and flat by turns."""
    o = []
    for k in range(4):
        x, y = k*.25, k*.25
        o += [rect(x, y, x + .5, y + .25), rect(x, y + .25, x + .25, y + .75)]
    return o


def well():
    """Interlocking # shapes: each bar runs past its neighbour and stops at the next."""
    o = []
    for x, y in ((0, 0), (.5, .5)):
        o += [[(x - .15, y + .15), (x + .65, y + .15)], [(x - .15, y + .35), (x + .65, y + .35)], [(x + .15, y - .15), (x + .15, y + .65)], [(x + .35, y - .15), (x + .35, y + .65)]]
    return o


DESIGNS = [
    d("chinese-ice-ray", "Cracked ice", "Chinese", (1, 1), cracks(20, 11)[0], OPENWORK,
      "Straight cracks running at random, like ice breaking on a pond: the most famous of Chinese window lattices.", "Twenty scattered points in a repeating square; the lines lie halfway between neighbouring points.", [LATTICE, YUANYE], 70, 1.8, ("random", "straight", "window"), adapted="The cracks are computed, and repeat with the tile."),
    d("chinese-plum-and-ice", "Plum blossom on ice", "Chinese", (1, 1), plum(), OPENWORK,
      "Five-petalled plum blossoms caught among cracks in ice, a sign of the end of winter.", "Eleven scattered points make the cracks as in cracked ice; a flower of five 0.062 lobes sits on two of the joints.", [LATTICE, YUANYE], 80, 1.6, ("random", "floral", "window"), adapted="The cracks are computed, and repeat with the tile."),
    d("chinese-lantern-frame", "Lantern frame", "Chinese", (1, 1.4),
      [[(0, 0), (1, 0)], [(0, 0), (0, 1.4)], rect(.2, .2, .8, 1.2), [(.5, 0), (.5, .2)], [(.5, 1.2), (.5, 1.4)], [(0, .5), (.2, .5)], [(0, .9), (.2, .9)], [(.8, .5), (1, .5)], [(.8, .9), (1, .9)]], OPENWORK,
      "A large open pane held by short struts, made to show a painting or let in lamplight.", "In each 1 x 1.4 bay a 0.6 x 1 pane is held by six struts.", [LATTICE, YUANYE], 32, 2.0, ("window", "straight", "simple")),
    d("chinese-hui", "Nested rectangles", "Chinese", (1, .6),
      [rect(0, 0, 1, .6), rect(.14, .14, .86, .46), rect(.32, .23, .68, .37), [(.5, 0), (.5, .23)], [(.5, .37), (.5, .6)], [(0, .3), (.32, .3)], [(.68, .3), (1, .3)]], OPENWORK,
      "Rectangle within rectangle, like the character hui (回), tied by struts along the middle.", "In each 1 x 0.6 bay, rectangles inset by 0.14 and then to 0.36 x 0.14, tied by four struts.", [LATTICE], 48, 1.8, ("window", "straight", "stiff")),
    d("chinese-begonia", "Begonia flowers", "Chinese", (1, 1), begonia(), OPENWORK,
      "Four-lobed crab-apple flowers on a grid, a favourite of Suzhou garden windows and paving.", "In each unit square four lobes of radius 0.2, tied to the sides, with a ring of radius 0.16 at each corner.", [LATTICE], 38, 1.7, ("window", "floral", "curved")),
    d("chinese-linked-lozenges", "Linked lozenges", "Chinese", (1, .5),
      [[(-.14, .25), (.25, .5 - .055), (.64, .25), (.25, .055), (-.14, .25)], [(.36, .25), (.75, .445), (1.14, .25), (.75, .055), (.36, .25)], [(0, 0), (1, 0)], [(.25, 0), (.25, .055)], [(.75, 0), (.75, .055)], [(.25, .445), (.25, .5)], [(.75, .445), (.75, .5)]], SURFACE,
      "Overlapping lozenges (fangsheng), a token of shared hearts, in a chain between rails.", "Lozenges 0.78 wide overlap by 0.28 and are tied to rails above and below.", [LATTICE], 48, 2.0, ("border", "straight"), rails=True),
    d("chinese-herringbone", "Herringbone", "Chinese", (1, 1), herringbone(), SURFACE,
      "Bricks laid upright and flat by turns, as in the paving of Chinese gardens.", "Bricks 0.5 x 0.25; each pair steps 0.25 across and up.", [YUANYE, wiki("Herringbone pattern")], 44, 1.9, ("straight", "paving")),
    d("chinese-well", "Well lattice", "Chinese", (1, 1), well(), OPENWORK,
      "Crossed pairs of bars shaped like the character for a well (井), locked with their neighbours.", "Pairs of bars 0.2 apart and 0.8 long, crossing at the middle of every square of a half-tile chequer; each end stops on the next pair.", [LATTICE, YUANYE], 38, 1.8, ("window", "straight")),
]
