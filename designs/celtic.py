"""Celtic: knotwork, spirals, keys and steps, following Romilly Allen."""
from math import cos, pi, radians, sin, sqrt

from geometry import *  # noqa: F403
from geometry import S3
from designs.base import *  # noqa: F403
from designs.base import d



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


def lozenges(cell):
    """Repeat a unit-square drawing over a grid of lozenges, standing on their points."""
    t = lambda s: [((u - v)/2, (u + v)/2) for u, v in s]
    out = [t(s) for s in cell]
    return out + shifted(out, .5, .5)


def triskele():
    out = [circle(.5, .5, .5)]
    for a in (90, 210, 330):
        x, y = .5 + .32*cos(radians(a)), .5 + .32*sin(radians(a))
        out += [spiral(x, y, .03, .24, a + 180, 1.6), [(x - .24*cos(radians(a)), y - .24*sin(radians(a))), (.5, .5)]]
    return out


def roundels():
    r = .24
    side = bez((0, r), (.5, .6), (1, r))
    out = [circle(0, 0, r), spiral(0, 0, .02, r, 0, 1), spiral(0, 0, .02, r, 180, 1)]
    cell = [side]
    for a in (90, 180, 270):
        cell += turned([side], a, .5, .5)
    return out + cell


def s_links():
    r = .25
    s = bez((0, r), (.35, r), (.65, -r), (1, -r))
    return [circle(0, 0, r), spiral(0, 0, .02, r, 90, 1.2), spiral(0, 0, .02, r, 270, 1.2), s] + turned([s], 90)


def steps():
    q = [(0, 3), (1, 3), (1, 4), (2, 4), (2, 5), (3, 5), (3, 6)]
    s = [q, [(6-x, y) for x, y in q], [(x, 6-y) for x, y in q], [(6-x, 6-y) for x, y in q]]
    s += [[(2, 2), (4, 2), (4, 4), (2, 4), (2, 2)], [(3, 1), (3, 2)], [(3, 4), (3, 5)], [(1, 3), (2, 3)], [(4, 3), (5, 3)]]
    return scaled(s, 1/6)


DESIGNS = [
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
    d("celtic-ring-chain", "Ring chain", "Celtic", (.5, .72), [[(0, 0), (.5, 0)], circle(.25, .36, .36)], SURFACE,
      "Rings linked in a chain between rails. Allen classes such chainwork as a Scandinavian taste.",
      "Rings of radius 0.36 every 0.5, touching the rails.", [ALLEN], 40, 2.0, ("border", "curved"), adapted=FLAT, rails=True),
    d("celtic-triskele", "Triskele roundels", "Celtic", (1, 1), triskele(), SURFACE,
      "Three spirals turning about a centre, each group in a ring.",
      "In a ring of diameter 1, three spirals of 1.6 turns and radius 0.24, centred 0.32 out so they touch the ring, and joined at the middle.", [wiki("Triskelion"), ALLEN], 48, 1.8, ("spiral", "curved")),
    d("celtic-linked-roundels", "Linked roundels", "Celtic", (1, 1), roundels(), SURFACE,
      "Spiral roundels joined by C-shaped curves, one of the two ways Allen shows of connecting spirals.",
      "Rings of radius 0.24 at the corners of a unit square, each holding a double spiral; curves bowed into the square join neighbours.", [ALLEN], 44, 1.8, ("spiral", "curved")),
    d("celtic-lozenge-key", "Lozenge key", "Celtic", (1, 1),
      lozenges([[(0, 0), (1, 0)], [(0, 0), (0, 1)], [(0, .2), (.8, .2), (.8, .8), (.2, .8), (.2, .4), (.6, .4), (.6, .6)]]), SURFACE,
      "Square spirals turned on their points, one in each lozenge, like the cross-shaft from Aberlady in Allen's book.",
      "A diagonal lattice. From one side of each lozenge a line winds inward in five turns, 0.2 of a side apart.", [ALLEN], 58, 1.8, ("key", "straight"), adapted="Each spiral is held only at its outer end."),
    d("celtic-diagonal-fret", "Diagonal fret", "Celtic", (1, 1),
      lozenges([[(0, 0), (1, 0)], [(.2, 0), (.2, .72), (.6, .72), (.6, .48)], [(.8, 1), (.8, .28), (.4, .28), (.4, .52)]]), SURFACE,
      "Hooks from neighbouring diagonal bars locked into each other, in the manner of the Pictish key patterns.",
      "Diagonal bars; between each pair, a hook from one side and the same hook turned half round from the other.", [ALLEN], 54, 1.8, ("key", "straight"), adapted="Each hook is held only at its foot."),
    d("celtic-steps", "Step pattern", "Celtic", (1, 1), steps(), SURFACE,
      "Stepped lozenges with a small square tied inside each, after the step patterns of enamels and manuscripts.",
      "On a grid of sixths, stairs run from the middle of each side to the next; a square of side 2 is tied to them.", [ALLEN], 36, 1.8, ("straight", "step")),
    d("celtic-knot-breaks", "Six-cord knot", "Celtic", (1, 4/6), knot(6, 4, [(1, 0), (3, 0), (5, 0)], []), SURFACE,
      "Allen's first step from plait to knot: breaking the plait at regular intervals leaves a row of linked knots.",
      "A plait of diagonal cords crossing at the odd points of a 6 x 4 grid. Level breaks at (1, 0), (3, 0), (5, 0); upright breaks at none.", [ALLEN], 54, 1.8, ("knot", "curved"), adapted=FLAT),
    d("celtic-knot-loops", "Looped knot", "Celtic", (1, 6/6), knot(6, 6, [(1, 0), (4, 3)], [(0, 1), (3, 4), (0, 5), (3, 2)]), SURFACE,
      "Pairs of upright and level breaks that turn the plait into a field of round loops.",
      "A plait of diagonal cords crossing at the odd points of a 6 x 6 grid. Level breaks at (1, 0), (4, 3); upright breaks at (0, 1), (3, 4), (0, 5), (3, 2).", [ALLEN], 54, 1.8, ("knot", "curved"), adapted=FLAT),
    d("celtic-ribbon-plait", "Ribbon plait", "Celtic", (1, 1), ribbons(4, 4), SURFACE,
      "Flat ribbons woven over and under. Only their edges are drawn, so it stays light but still reads as weaving.",
      "Ribbons 0.1 wide run diagonally, crossing every 0.25. At each crossing the edges of the lower ribbon stop at the upper one.", [ALLEN], 46, 1.5, ("knot", "woven")),
    d("celtic-ribbon-knot", "Ribbon knot", "Celtic", (1, 1), ribbons(6, 6, [(1, 0), (3, 0), (5, 0)], [(0, 3)], .22), SURFACE,
      "Knots of flat ribbon, passing over and under, linked side by side in rows.",
      "A plait of ribbons crossing at the odd points of a 6 x 6 grid, with level breaks at (1,0), (3,0) and (5,0) and an upright break at (0,3).", [ALLEN], 60, 1.4, ("knot", "woven", "curved")),
    d("celtic-s-spirals", "S-linked spirals", "Celtic", (1, 1), s_links(), SURFACE,
      "Double spirals joined to all four neighbours by S-shaped curves, the other way Allen shows of connecting spirals.",
      "A double spiral of radius 0.25 at each corner of a unit square; an S-curve joins each to the next, across and up.", [ALLEN], 42, 1.8, ("spiral", "curved")),
]
