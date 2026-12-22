"""Modern patterns."""
from math import cos, pi, radians, sin, sqrt

from geometry import *  # noqa: F403
from geometry import S3
from designs.base import *  # noqa: F403
from designs.base import d

from shapely import affinity
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union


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


def sunburst():
    o = [[(0, 0), (1, 0)], arc(.5, 0, .5, 0, 180), arc(.5, 0, .14, 0, 180)]
    return o + [[(.5 + r*cos(radians(a)), r*sin(radians(a))) for r in (.14, .5)] for a in range(20, 170, 20)]


def towers():
    s = [(0, 0), (0, .2), (.1, .2), (.1, .45), (.2, .45), (.2, .75), (.3, .75), (.3, 1.1)]
    o = [s, [(.6 - x, y) for x, y in s], [(0, 0), (.6, 0)], [(.3, 0), (.3, .75)]]
    return o + [[(.2, 0), (.2, .45)], [(.4, 0), (.4, .45)], [(0, .2), (0, 1.1)]]


def whiplash():
    a = bez((.5, 0), (.5, .5), (.02, .3), (.1, .85), (.33, 1.0), (.5, .62))
    bud = [bez((.5, .62), (.32, .8), (.44, .98), (.5, 1.2)), bez((.5, .62), (.68, .8), (.56, .98), (.5, 1.2))]
    return [a] + flip_x([a]) + bud + [[(.5, 0), (.5, .62)], [(0, 0), (1, 0)], [(0, 0), (0, 1.2)]]


def breeze():
    o = [[(0, 0), (1, 0)], [(0, 0), (0, 1)]]
    for a in (0, 90, 180, 270):
        o += turned([arc(0, 0, .36, 0, 90), [(0, 0), (.5, .5)], arc(.5, .5, .2, 0, 90)], a, .5, .5)
    return o


def ripple():
    o = []
    for x, y in ((0, 0), (.5, .5)):
        o += [circle(x, y, r) for r in (.17, .33)] + [polygon(4, .5, 0, x, y)]
        o += [[(x + .17*c, y + .17*s), (x + .5*c, y + .5*s)] for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1))]
    return o


DESIGNS = [
    d("modern-spade-and-fan", "Spade and fan", "Modern", (1, .5), None, MODERN,
      "Overlapping fans, each with a spade at its heart. Drawn for a set of 3D-printed desk shelves in the spirit of Art Deco scallops.",
      "Scales of radius 0.5, each row half a scale across and 0.25 up. The outer 30% of each scale is five slots 24° wide; a spade 0.28 tall sits below them.",
      [], 50, 2.0, ("art deco", "shelf", "curved"), holes=spade_fan()),

    d("modern-sunburst", "Sunburst", "Modern", (1, .5), sunburst(), OPENWORK,
      "Half-round suns with straight rays, the emblem of 1920s doors, gates and radio sets.", "A half-circle of diameter 1 on a rail, a half-ring of radius 0.14 at its foot, and rays every 20°.", [wiki("Art Deco")], 46, 1.6, ("deco", "fan", "border"), rails=True),
    d("modern-skyline", "Stepped towers", "Modern", (.6, 1.1), towers(), OPENWORK,
      "Setback towers in rows, after the lift doors and grilles of Art Deco skyscrapers.", "Each tower steps in by 0.1 at heights 0.2, 0.45 and 0.75 and ends in a mast, on rails 1.1 apart.", [wiki("Art Deco")], 46, 1.7, ("deco", "straight", "fence"), rails=True),
    d("modern-whiplash", "Whiplash tulips", "Modern", (1, 1.2), whiplash(), OPENWORK,
      "Buds between long whiplash stems, in the spirit of Art Nouveau balconies.", "On each stem a pointed bud; two lines leave the foot, swing wide and curl back to the bud. Uprights and rails frame every flower.", [wiki("Art Nouveau")], 44, 1.7, ("nouveau", "floral", "curved"), rails=True),
    d("modern-breeze-block", "Breeze block", "Modern", (1, 1), breeze(), OPENWORK,
      "A pierced concrete block of the 1950s and 60s: crossing arms, a round eye and curved corners.", "In each unit square two diagonals, a ring of radius 0.2 and a quarter-circle of radius 0.36 at each corner.", [wiki("Breeze block")], 40, 2.2, ("screen", "stiff", "block")),
    d("modern-ripples", "Boxed ripples", "Modern", (1, 1), ripple(), OPENWORK,
      "Rings inside tilted squares, like ripples in tiled pools.", "On a diagonal grid of squares, rings of radius 0.17 and 0.33 round every centre, tied by four struts.", [wiki("Art Deco")], 42, 1.7, ("deco", "curved", "stiff")),
]
