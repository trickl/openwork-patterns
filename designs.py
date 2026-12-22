"""The patterns. Each is one rectangular repeat, drawn as centre-lines (or, for one, as holes).

Lengths are in tile units: a repeat is `period` tiles, and `tile` mm is one unit. Everything the
library publishes is generated from this file by build.py; edit here, never in patterns/.
"""
from math import cos, pi, sin

from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union
from shapely import affinity

from geometry import S3, arc, circle, curve, polygon, quatrefoil, shifted, star, triangles

WIKI = "https://en.wikipedia.org/wiki/"
ALLEN = ("J. Romilly Allen, Celtic Art in Pagan and Christian Times (1904), on plaitwork and knotwork", "https://www.gutenberg.org/ebooks/76733")
BOURGOIN = ("Jules Bourgoin, Les éléments de l'art arabe: le trait des entrelacs (1879)", "https://archive.org/details/gri_33125012261786")
WAGARA = ("Nippon.com, Traditional Japanese patterns", "https://www.nippon.com/en/japan-data/h00478/traditional-japanese-patterns.html")
KUMIKO = ("Kumiko woodworking", WIKI + "Kumiko_(woodworking)")
MAKER = ("Kumiko Pattern Generator on MakerWorld: a very good parametric generator for more of these", "https://makerworld.com/models/1162373")
TRACERY = ("Looking at Buildings: Gothic windows and tracery", "https://www.lookingatbuildings.org.uk/styles/medieval/walls-and-windows/gothic-windows-and-tracery.html")
JALI = ("Pierced window screen (jali), Mughal, 16th century, The Met", "https://www.metmuseum.org/art/collection/search/453343")
CIRCLES = ("Overlapping circles grid", WIKI + "Overlapping_circles_grid")
SCREEN = ("Marble transenna (openwork screen) found in Rome, 700s-800s, Cleveland Museum of Art", "https://www.clevelandart.org/art/1920.287")

OPENWORK = "openwork"   # the motif is at home in pierced stone, joined wood or metal
SURFACE = "surface"     # known chiefly as painted, carved or inlaid ornament; adapted here
MODERN = "modern"


def spade_fan():
    """Holes of the spade-and-fan: overlapping scales, each a fan of slots over a spade."""
    rib, r = .04, .5
    c = lambda x, y, q: Point(x, y).buffer(q, quad_segs=12)
    hidden = unary_union([c(-r, -r/2, r + rib/2), c(r, -r/2, r + rib/2), c(0, -r, r + rib/2)])
    band = c(0, 0, r - rib/2).difference(c(0, 0, .7*r)).difference(hidden)
    holes = []
    for i in range(5):
        a = [30 + 24*i, 54 + 24*i]
        holes.append(band.intersection(Polygon([(0, 0)] + arc(0, 0, 1, *a)).buffer(-rib/2)))
    f = lambda t: tuple((1-t)**3*p + 3*(1-t)**2*t*q + 3*(1-t)*t*t*u + t**3*v for p, q, u, v in ((0, .08, .52, .47), (1, .78, .66, .38)))
    half = unary_union([Polygon(curve(f, 16) + [(0, .38)]), Point(.25, .37).buffer(.222, quad_segs=8),
                        Polygon([(0, .4), (.06, .4), (.07, .15), (.2, 0), (0, 0)])])
    spade = unary_union([half, affinity.scale(half, -1, 1, origin=(0, 0))]).buffer(.01).buffer(-.01)
    holes.append(affinity.translate(affinity.scale(spade, .56*r, .56*r, origin=(0, 0)), 0, .09*r))
    out = []
    for h in holes:
        h = h.buffer(-.012).buffer(.012, quad_segs=3).simplify(.001)
        out += [list(g.exterior.coords) for g in getattr(h, "geoms", [h]) if g.area > .0005]
    return out + shifted(out, .5, .25)


def meander():
    line = [(0, 0), (5, 0), (5, 4), (2, 4), (2, 2), (3, 2), (3, 3), (4, 3), (4, 1), (1, 1), (1, 5), (6, 5), (6, 0)]
    s = [[(x/6, (y+1)/6) for x, y in line], [(0, 0), (1, 0)], [(2.5/6, 0), (2.5/6, 1/6)], [(3.5/6, 1), (3.5/6, 7/6)]]
    return s


def scroll():
    turns, r0, r1 = 1.75, .04, .44
    f = lambda t: (.5 + (r0+(r1-r0)*t)*cos(-pi/2 + 2*pi*turns*(t-1)), r1 + (r0+(r1-r0)*t)*sin(-pi/2 + 2*pi*turns*(t-1)))
    return [curve(f, 72), [(0, 0), (1, 0)]]


def meander_box():
    p = lambda *q: [(x/8, y/8) for x, y in q]
    return [p((0, 0), (8, 0)), p((1, 0), (1, 3), (3, 3), (3, 1), (2, 1), (2, 2)), p((4, 0), (4, 4)), p((8, 0), (8, 4)),
            p((4, 0), (8, 4)), p((4, 4), (8, 0))]


def ogee_net():
    h = 1.5
    a = curve(lambda t: (.25 + .25*cos(2*pi*t), h*t))
    b = curve(lambda t: (.75 - .25*cos(2*pi*t), h*t))
    return [a, b]


def triquetra():
    r = .433
    c = [(.5 + r/S3*cos(a), .5 + r/S3*sin(a)) for a in (pi/2*3, pi/6, pi/6*5)]
    out = [circle(.5, .5, .5)]
    for i, (x, y) in enumerate(c):  # the half of each circle that lies inside the other two
        mid = [90, 210, 330][i]
        out.append(arc(x, y, r, mid - 90, mid + 90))
    return out


def loops():
    w = .21
    h = arc(1-w, .5, w, -90, 90) + arc(w, .5, w, 90, 270) + [(1-w, .5-w)]
    return [h, [(y, x) for x, y in h]]


def twelve():
    base = [star(12, .5, 67.5, 0)]
    s, d = 2*.5*.2679491924, 1/S3
    apo = s/(2*S3)
    base += [star(3, apo, 67.5, 90, .5, d/2), star(3, apo, 67.5, 30, .5, -d/2)]
    return base + shifted(base, .5, S3/2)


def asanoha():
    out = []
    for t in triangles():
        g = (sum(p[0] for p in t)/3, sum(p[1] for p in t)/3)
        out += [t + t[:1]] + [[g, p] for p in t]
    return out


def kagome():
    mid = lambda p, q: ((p[0]+q[0])/2, (p[1]+q[1])/2)
    return [[mid(t[0], t[1]), mid(t[1], t[2]), mid(t[2], t[0]), mid(t[0], t[1])] for t in triangles()]


def kikko():
    base = [polygon(6, 1/S3, 90), polygon(6, .52/S3, 90)]
    for k in (0, 2, 4):
        a = pi/2 + k*pi/3
        base.append([(q/S3*cos(a), q/S3*sin(a)) for q in (.52, 1)])
    return base + shifted(base, .5, S3/2)


def d(id, name, tradition, period, strokes, kind, about, drawn, sources, tile=40, bar=2.0, tags=(), holes=None, adapted=""):
    return dict(id=id, name=name, tradition=tradition, period=period, strokes=strokes, holes=holes, kind=kind, about=about,
                drawn=drawn, sources=sources, tile=tile, bar=bar, tags=list(tags), adapted=adapted)


RAILS = "Rails are part of the repeat, so stacked rows stay tied together."

DESIGNS = [
    d("roman-crossed-railing", "Crossed railing", "Roman", (1, 1),
      [[(0, 0), (1, 0)], [(0, 0), (0, 1)], [(0, 0), (1, 1)], [(0, 1), (1, 0)], circle(.5, .5, .15)], OPENWORK,
      "Square bays braced corner to corner, with a ring where the braces cross. Every bay is triangulated, so it is one of the stiffest patterns here.",
      "A square, both its diagonals, and a ring of radius 0.15 at the middle.", [SCREEN], 34, 2.2, ("railing", "screen", "stiff")),
    d("roman-scale-screen", "Scale screen", "Roman", (1, 1), [arc(.5, 0, .5, 0, 180), arc(0, .5, .5, 0, 90), arc(1, .5, .5, 90, 180)], OPENWORK,
      "Overlapping half-circles, like fish scales or roof tiles.",
      "Half-circles of diameter 1 side by side; each row is half a tile up and half a tile across from the last.", [SCREEN], 26, 2.0, ("screen", "curved")),
    d("roman-interlaced-circles", "Interlaced circles", "Roman", (1, 1), [circle(0, 0, .5**.5)], SURFACE,
      "Circles overlapping on a square grid, which read as four-petalled flowers. Common in Roman mosaic, and found in many other cultures.",
      "Circles of radius 0.7071 centred on every corner of a unit square grid, so four meet at each square's middle.", [CIRCLES], 30, 2.0, ("curved", "floral")),
    d("gothic-quatrefoil", "Quatrefoil in circles", "Gothic", (1, 1), [circle(.5, .5, .5)] + quatrefoil(.5, .5, .27, .23), OPENWORK,
      "Four-lobed openings in touching circles, a mainstay of pierced stone parapets and window heads.",
      "A circle of diameter 1 touching its neighbours; inside it four lobes of radius 0.23 centred 0.27 from the middle, trimmed where they meet.",
      [("Quatrefoil", WIKI + "Quatrefoil"), TRACERY], 36, 2.0, ("parapet", "curved")),
    d("gothic-reticulated", "Reticulated tracery", "Gothic", (1, 1.5), ogee_net(), OPENWORK,
      "A net of double-curved (ogee) cells, after English window tracery of the early 14th century.",
      "Pairs of mirrored waves x = 0.25 ± 0.25 cos(2πy/1.5) touch where they swing together, and make the net.",
      [("Reticulated tracery", WIKI + "Reticulated_tracery"), TRACERY], 24, 2.0, ("window", "curved")),
    d("gothic-intersecting-arches", "Intersecting arches", "Gothic", (.5, 1.566),
      [[(0, 0), (.5, 0)], [(0, 0), (0, .7)], arc(1, .7, 1, 180, 120), arc(-1, .7, 1, 0, 60)], OPENWORK,
      "Uprights that branch into equal arcs and cross to make pointed arches, after window tracery of around 1300. It also makes a good fence.",
      "Uprights every 0.5, 0.7 tall. From the top of each, arcs of radius 1 spring left and right to the rail above. " + RAILS, [TRACERY], 32, 2.0, ("fence", "window", "arches")),
    d("greek-meander", "Greek key", "Greek", (1, 7/6), meander(), SURFACE,
      "The classic continuous meander: one unbroken line that winds in and back out again.",
      "On a grid of sixths: (0,0) (5,0) (5,4) (2,4) (2,2) (3,2) (3,3) (4,3) (4,1) (1,1) (1,5) (6,5) (6,0), then repeat. " + RAILS,
      [("Meander (art)", WIKI + "Meander_(art)")], 34, 2.0, ("border", "straight"), adapted="Rails and two short ties a repeat were added; the original floats free."),
    d("greek-running-scroll", "Running scroll", "Greek", (1, .95), scroll(), SURFACE,
      "The wave scroll, or 'running dog': a row of spirals rolling along a rail.",
      "A spiral of 1.75 turns, radius growing from 0.04 to 0.44, that lands on the rail beneath it. " + RAILS, [("Vitruvian scroll", WIKI + "Vitruvian_scroll")],
      34, 2.0, ("border", "curved"), adapted="Rails were added. Each spiral is held only at its foot, so it can flex."),
    d("greek-key-and-box", "Key and box", "Greek", (1, .5), meander_box(), SURFACE,
      "A hooked key alternating with crossed squares. The crossed squares carry the load, so it is the strongest of the key patterns.",
      "On a grid of eighths: a hook (1,0) (1,3) (3,3) (3,1) (2,1) (2,2), then a 4 x 4 square with both diagonals. " + RAILS,
      [("Meander (art)", WIKI + "Meander_(art)")], 56, 2.0, ("border", "straight"), adapted="Rails were added, and the key is a simplified single hook."),
    d("celtic-plait", "Three-cord plait", "Celtic", (1.6, 1),
      [curve(lambda t, k=k: (1.6*t, .5 + .5*sin(2*pi*(t + k/3)))) for k in range(3)] + [[(0, 0), (1.6, 0)]], SURFACE,
      "A plain three-cord plait, the starting point of much interlaced ornament.",
      "Three sine waves of height 1 and length 1.6, a third of a wave apart. " + RAILS, [ALLEN], 26, 2.0, ("border", "knot", "curved"),
      adapted="Cords cross on one level instead of passing over and under."),
    d("celtic-triquetra", "Triquetra roundels", "Celtic", (1, 1), triquetra(), SURFACE,
      "The three-cornered knot, each in its own ring.",
      "Three circles of radius 0.433, each passing through the others' centres; keep only the half of each that lies inside the others. The points touch a ring of diameter 1.",
      [("Triquetra", WIKI + "Triquetra"), ALLEN], 36, 2.0, ("knot", "curved"), adapted="Cords cross on one level; the ring ties each knot to its neighbours."),
    d("celtic-linked-loops", "Linked loops", "Celtic", (1, 1), loops(), SURFACE,
      "Two long loops crossing at right angles, repeated so that each touches the next. The knot is often called Solomon's knot and is much older than Celtic art.",
      "A round-ended loop 1 long and 0.42 wide, and the same turned a quarter turn, sharing a centre.", [("Solomon's knot", WIKI + "Solomon%27s_knot")],
      30, 2.0, ("knot",), adapted="Cords cross on one level instead of linking."),
    d("islamic-star-and-cross", "Star and cross", "Islamic", (1, 1), [star(8, .5, 45, 0, .5, .5)], SURFACE,
      "Eight-pointed stars touching at the tips, which leave pointed crosses between them. Best known in tilework.",
      "Two squares, one turned 45°, make an eight-pointed star of radius 0.5; keep the outline and set one in every unit square.",
      [BOURGOIN], 34, 2.2, ("star", "straight"), adapted="Tiles become openings. Stars meet at their tips, so keep the bars generous."),
    d("islamic-octagon-star", "Octagon star", "Islamic", (1, 1), [star(8, .5, 67.5), star(4, .2071068, 67.5, 45, .5, .5), polygon(8, .5411961, 22.5)], OPENWORK,
      "Eight-pointed stars, each set in an octagon, with small four-pointed stars between. Stars within octagons are a familiar scheme in Mughal stone jali screens.",
      "Tile with octagons and squares, and keep the octagons. From the middle of every side draw two lines at 67.5° to that side, until they meet the next.", [JALI, BOURGOIN], 40, 1.8, ("star", "screen", "straight")),
    d("islamic-twelve-point-star", "Twelve-point star", "Islamic", (1, S3), twelve(), OPENWORK,
      "Twelve-pointed stars on a triangular grid.",
      "Tile with twelve-sided polygons and triangles. From the middle of every side draw two lines at 67.5° to that side, until they meet the next.", [BOURGOIN, JALI], 46, 1.8, ("star", "screen", "straight")),
    d("japanese-asanoha", "Asanoha (hemp leaf)", "Japanese", (1, S3), asanoha(), OPENWORK,
      "The hemp-leaf pattern, among the best known in kumiko joinery. Every opening is a triangle, so it is very stiff.",
      "A grid of equal triangles of side 1, with each triangle's middle joined to its three corners.", [WAGARA, KUMIKO, MAKER], 28, 1.6, ("kumiko", "straight", "stiff")),
    d("japanese-kagome", "Kagome (basket weave)", "Japanese", (1, S3), kagome(), OPENWORK,
      "Straight lines in three directions, as in a woven bamboo basket, leaving hexagons and triangles.",
      "Join the midpoints of the sides of every triangle in a grid of side 1.", [WAGARA, KUMIKO, MAKER], 24, 1.8, ("kumiko", "straight", "stiff")),
    d("japanese-kikko", "Nested kikko (tortoiseshell)", "Japanese", (1, S3), kikko(), OPENWORK,
      "Tortoiseshell hexagons, each holding a smaller one on three struts.",
      "Hexagons of side 0.577 in a honeycomb; in each, a hexagon 0.52 times the size, tied to alternate corners.", [WAGARA, KUMIKO, MAKER], 27, 1.8, ("kumiko", "straight")),
    d("modern-spade-and-fan", "Spade and fan", "Modern", (1, .5), None, MODERN,
      "Overlapping fans, each with a spade at its heart. Drawn for a set of 3D-printed desk shelves in the spirit of Art Deco scallops.",
      "Scales of radius 0.5, each row half a scale across and 0.25 up. The outer 30% of each scale is five slots 24° wide; a spade 0.28 tall sits below them.",
      [], 50, 2.0, ("art deco", "shelf", "curved"), holes=spade_fan()),
]
