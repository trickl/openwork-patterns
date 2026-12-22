"""Japanese patterns."""
from math import cos, pi, radians, sin, sqrt

from geometry import *  # noqa: F403
from geometry import S3
from designs.base import *  # noqa: F403
from designs.base import d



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


def mix(a, b, t):
    return a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t


def middle(c):
    return sum(p[0] for p in c)/3, sum(p[1] for p in c)/3


def cherry(c):
    m = middle(c)
    o = []
    for i in range(3):
        a, b, k = c[i], c[(i+1) % 3], mix(c[i], c[(i+1) % 3], .5)
        o += [[mix(a, b, .28), mix(k, m, .62), mix(a, b, .72)], [mix(k, m, .62), m]]
    return o


def paired():
    o, k = [], .13
    for x, y in ((0, 0), (.5, S3/2)):
        for a in (0, 60, 120):
            c, s = cos(radians(a)), sin(radians(a))
            o += [[(x - w*s, y + w*c), (x + c - w*s, y + s + w*c)] for w in (k, -k)]
    return o


def bishamon():
    """Three hexagons joined about a corner, with the inner sides left out."""
    r = 1/3
    o = []
    for x, y in ((0, 0), (.5, S3/2)):
        for a in (0, 120, 240):
            cx, cy = x + r*cos(radians(a)), y + r*sin(radians(a))
            o.append([(cx + r*cos(radians(a + k)), cy + r*sin(radians(a + k))) for k in range(-120, 121, 60)])
    return o


def square_hemp():
    c = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
    o = [c, [(0, 0), (1, 1)], [(1, 0), (0, 1)]]
    for i in range(4):
        a, b = c[i], c[i+1]
        k = mix(mix(a, b, .5), (.5, .5), .414)
        o += [[a, k, b], [k, (.5, .5)]]
    return o


def waves():
    from shapely.geometry import LineString, Point
    from shapely.ops import unary_union
    o = []
    for x, y in ((.5, 0), (0, .25), (1, .25)):
        front = unary_union([Point(x + a, y - b).buffer(.499, quad_segs=32) for a, b in ((.5, .25), (-.5, .25), (0, .5))])
        for r in (.5, .345, .19):
            g = LineString(arc(x, y, r, 0, 180)).difference(front)
            o += [list(p.coords) for p in getattr(g, "geoms", [g]) if p.length > .01]
    return o


def cypress():
    """Slats laid in a slanting weave: each runs under its neighbour's edge."""
    u, v = (.5, .25), (-.5, .25)
    at = lambda i, j: (i*u[0]/2 + j*v[0]/2, i*u[1]/2 + j*v[1]/2)
    o = []
    for i in range(-1, 4):
        for j in range(-1, 4):
            if (i - j) % 4 == 0:
                o.append([at(i, j), at(i + 2, j)])
                o.append([at(i, j), at(i, j + 2)])
                o.append([at(i, j + 1), at(i + 1, j + 1)])
    return o


def arrows():
    o = [[(0, 0), (0, 1)], [(.5, 0), (.5, 1)], [(.25, 0), (.25, 1)]]
    for y in (0, .5):
        o += [[(0, y + .2), (.25, y), (.5, y + .2)], [(.5, y), (.75, y + .2), (1, y)]]
    return o + [[(.75, 0), (.75, 1)]]


def pine_bark():
    q = [(0, .4), (.325, .5625), (.175, .6375), (.5, .8)]
    return [[(abs(i - x), abs(j - y)) for x, y in q] for i in (0, 1) for j in (0, .8)]


def measures():
    o = [[(0, 0), (1, 0)], [(0, 0), (0, 1)]]
    for r in (.34, .17):
        o.append([(.5 - r, .5 - r), (.5 + r, .5 - r), (.5 + r, .5 + r), (.5 - r, .5 + r), (.5 - r, .5 - r)])
    return o + [[(0, 0), (.33, .33)], [(1, 0), (.67, .33)], [(0, 1), (.33, .67)], [(1, 1), (.67, .67)]]


def paulownia():
    """Rounded flowers of four petals on a leaning lattice: hanabishi."""
    o = [[(0, 0), (.5, .35), (0, .7)], [(1, 0), (.5, .35), (1, .7)]]
    for x, y in ((.5, 0), (0, .35), (1, .35), (.5, .7)):
        o += [petal(x, y, 0, .34, .1), petal(x, y, 180, .34, .1), petal(x, y, 90, .23, .1), petal(x, y, 270, .23, .1)]
        o += [[(x - .25, y + .175), (x, y), (x + .25, y - .175)], [(x - .25, y - .175), (x, y), (x + .25, y + .175)]]
    return o


DESIGNS = [
    d("japanese-asanoha", "Asanoha (hemp leaf)", "Japanese", (1, S3), asanoha(), OPENWORK,
      "The hemp-leaf pattern, among the best known in kumiko joinery. Every opening is a triangle, so it is very stiff.",
      "A grid of equal triangles of side 1, with each triangle's middle joined to its three corners.", [WAGARA, KUMIKO, MAKER], 28, 1.6, ("kumiko", "straight", "stiff")),
    d("japanese-kagome", "Kagome (basket weave)", "Japanese", (1, S3), kagome(), OPENWORK,
      "Straight lines in three directions, as in a woven bamboo basket, leaving hexagons and triangles.",
      "Join the midpoints of the sides of every triangle in a grid of side 1.", [WAGARA, KUMIKO, MAKER], 24, 1.8, ("kumiko", "straight", "stiff")),
    d("japanese-kikko", "Nested kikko (tortoiseshell)", "Japanese", (1, S3), kikko(), OPENWORK,
      "Tortoiseshell hexagons, each holding a smaller one on three struts.",
      "Hexagons of side 0.577 in a honeycomb; in each, a hexagon 0.52 times the size, tied to alternate corners.", [WAGARA, KUMIKO, MAKER], 27, 1.8, ("kumiko", "straight")),

    d("japanese-seigaiha", "Seigaiha (sea waves)", "Japanese", (1, .5), waves(), SURFACE,
      "Overlapping fans of rings that stand for a calm sea.", "At every wave centre draw half-circles of radius 0.5, 0.345 and 0.19; each row is half a wave across and 0.25 up, and is hidden where the waves in front cover it.", [WAGARA], 40, 1.4, ("curved", "waves")),
    d("japanese-sakura", "Cherry blossom lattice", "Japanese", (1, S3), triangle_grid(cherry), OPENWORK,
      "Six notched petals round every joint, in the manner of kumiko cherry-blossom panels.", "A grid of equal triangles of side 1; in each side a notch from 0.28 to 0.72 of its length points inward, and the three points meet in the middle.", [KUMIKO, MAKER], 36, 1.5, ("kumiko", "floral", "stiff"), adapted="A free version of the idea, not a joiner's setting-out."),
    d("japanese-paired-lattice", "Paired lattice", "Japanese", (1, S3), paired(), OPENWORK,
      "Pairs of thin strips crossing in three directions, like open basketwork or fine kumiko.", "On a grid of equal triangles of side 1, each line is replaced by two, 0.13 to either side.", [KUMIKO, MAKER], 42, 1.4, ("kumiko", "woven", "stiff"), adapted="A free version of the idea, not a joiner's setting-out."),
    d("japanese-bishamon-kikko", "Bishamon tortoiseshell", "Japanese", (1, S3), bishamon(), SURFACE,
      "Three hexagons merged into one, locked with their neighbours. It is named for the armour of the guardian Bishamonten.", "In a honeycomb, group the hexagons in threes round a shared corner and leave out the sides inside each group.", [WAGARA], 34, 2.0, ("honeycomb",)),
    d("japanese-kaku-asanoha", "Square hemp leaf", "Japanese", (1, 1), square_hemp(), OPENWORK,
      "The hemp leaf worked on a square grid, giving eight-pointed stars.", "A unit square with its diagonals; the middle of each quarter joined to its three corners.", [KUMIKO, MAKER], 36, 1.6, ("kumiko", "star", "stiff")),
    d("japanese-higaki", "Higaki (cypress fence)", "Japanese", (1, .5), cypress(), SURFACE,
      "Slats woven at a slant, like the thin cypress boards of a garden fence.", "On a grid of flat lozenges, long slats lie up to the right and up to the left by turns, each stopping against the next.", [WAGARA], 60, 1.8, ("woven", "fence", "straight")),
    d("japanese-yagasuri", "Yagasuri (arrow feathers)", "Japanese", (1, 1), arrows(), SURFACE,
      "Columns of arrow feathers pointing up and down by turns.", "Uprights every 0.25; between them short slanting bars every 0.5, V-shaped in one column and turned over in the next.", [WAGARA], 36, 1.8, ("chevron", "straight", "fence")),
    d("japanese-matsukawabishi", "Matsukawabishi (pine bark)", "Japanese", (1, .8), pine_bark(), SURFACE,
      "Lozenges with stepped edges, likened to the peeling bark of a pine.", "Lozenges 1 wide; each side steps back once at its middle, all at a slope of a half.", [WAGARA], 42, 2.0, ("straight", "lattice")),
    d("japanese-masu", "Masu (nested measures)", "Japanese", (1, 1), measures(), SURFACE,
      "Squares inside squares, like nested rice measures seen from above.", "In each unit square, squares of side 0.68 and 0.34, tied at the corners.", [wiki("Masu (measurement)")], 32, 1.8, ("straight", "stiff"), adapted="The corner ties were added."),
    d("japanese-hanabishi", "Hanabishi (flower lozenge)", "Japanese", (1, .7), paulownia(), SURFACE,
      "A four-petalled flower in every opening of a flat lozenge lattice.", "A lozenge lattice 1 x 0.7; from each middle four pointed petals reach towards the corners, and bars tie them to the sides.", [WAGARA], 48, 1.4, ("floral", "lattice"), adapted="The ties behind the flower were added."),
]
