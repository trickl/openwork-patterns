"""Gothic: window tracery, pierced parapets and rose windows."""
from math import cos, pi, radians, sin, sqrt

from geometry import *  # noqa: F403
from geometry import S3
from designs.base import *  # noqa: F403
from designs.base import d



def ogee_net():
    h = 1.5
    a = curve(lambda t: (.25 + .25*cos(2*pi*t), h*t))
    b = curve(lambda t: (.75 - .25*cos(2*pi*t), h*t))
    return [a, b]


def two_rows(strokes):
    return strokes + shifted(strokes, .5, S3/2)


def swirl(n, r=.5):
    """Commas whirling round a circle: a half-circle from the centre to the rim, n times."""
    return [circle(0, 0, r)] + [arc(r/2*cos(radians(a)), r/2*sin(radians(a)), r/2, a - 180, a) for a in (90 + 360*k/n for k in range(n))]


def panels():
    row = [[(0, 0), (0, .75)], [(.5, 0), (.5, .75)], arc(.5, .75, .5, 180, 120), arc(0, .75, .5, 0, 60), arc(1, .75, .5, 180, 120), arc(.5, .75, .5, 0, 60)]
    return row + shifted(row, .25, 1.183)


def rose():
    out = [circle(.5, .5, .5), circle(.5, .5, .13)]
    for k in range(8):
        a, m = radians(45*k), radians(45*k + 22.5)
        out.append([(.5 + r*cos(a), .5 + r*sin(a)) for r in (.13, .5)])
        c = .33*cos(pi/8)
        out.append(arc(.5 + c*cos(m), .5 + c*sin(m), .33*sin(pi/8), 45*k - 67.5, 45*k + 112.5))
    return out


def two_light():
    y = .7
    return [[(0, 0), (1, 0)], [(0, 0), (0, y)], [(.5, 0), (.5, y)], arc(1, y, 1, 180, 120), arc(0, y, 1, 0, 60),
            arc(.5, y, .5, 180, 120), arc(0, y, .5, 0, 60), arc(1, y, .5, 180, 120), arc(.5, y, .5, 0, 60), circle(.5, y + .559, .25)]


def curved_triangles():
    out = []
    for x, y in ((0, 0), (.5, S3/2)):
        out += [arc(x, y, 1, 0, 60), arc(x + 1, y, 1, 120, 180), arc(x + .5, y + S3/2, 1, 240, 300)]
    return out


DESIGNS = [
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
    d("gothic-trefoil", "Trefoil roundels", "Gothic", (1, S3), two_rows([circle(0, 0, .5)] + foils(3, 0, 0, .25, .25)), OPENWORK,
      "Three-lobed openings in rings packed like coins.", "Rings of diameter 1 in close-packed rows; in each, three lobes of radius 0.25 centred 0.25 out.", [TRACERY, wiki("Trefoil")], 34, 1.8, ("parapet", "curved")),
    d("gothic-cinquefoil", "Cinquefoil roundels", "Gothic", (1, 1), [circle(.5, .5, .5)] + foils(5, .5, .5, .3, .2), OPENWORK,
      "Five-lobed openings in touching rings.", "Rings of diameter 1 on a square grid; in each, five lobes of radius 0.2 centred 0.3 out.", [TRACERY, wiki("Foil (architecture)")], 38, 1.8, ("window", "curved")),
    d("gothic-trefoil-lancets", "Lancets with trefoil heads", "Gothic", (.5, 1.233),
      [[(0, 0), (.5, 0)], [(0, 0), (0, .8)], arc(.5, .8, .5, 180, 120), arc(0, .8, .5, 0, 60)] + foils(3, .25, .87, .125, .125), OPENWORK,
      "Tall pointed lights, each with a trefoil in its head.", "Uprights every 0.5, 0.8 tall, joined by equilateral pointed arches; a trefoil of three 0.125 lobes fills each head.", [TRACERY], 40, 1.8, ("fence", "window", "arches"), rails=True),
    d("gothic-lozenge-quatrefoil", "Quatrefoils in lozenges", "Gothic", (1, 1),
      [[(0, .5), (.5, 1), (1, .5), (.5, 0), (0, .5)]] + foils(4, .5, .5, .2, .1536, 45) + foils(4, 0, 0, .2, .1536, 45), OPENWORK,
      "A diagonal lattice with a quatrefoil pressed into every opening, as on pierced parapets.",
      "Lines joining the middles of a unit square's sides; in each lozenge, four lobes of radius 0.154 centred 0.2 out, facing its sides.", [TRACERY, wiki("Quatrefoil")], 40, 1.6, ("parapet", "lattice")),
    d("gothic-whirling-daggers", "Whirling mouchettes", "Gothic", (1, S3), two_rows(swirl(3)), OPENWORK,
      "Three curved daggers, or mouchettes, chasing each other round a ring: the most playful trick of flowing tracery.",
      "In each ring of diameter 1, three half-circles of diameter 0.5 run from the centre to the rim.", [TRACERY, wiki("Mouchette")], 36, 2.0, ("window", "curved", "whirl")),
    d("gothic-panel-tracery", "Panel tracery", "Gothic", (1, 2.366), panels(), OPENWORK,
      "Rows of upright panels with pointed heads, each row standing on the points of the one below, in the English Perpendicular manner.",
      "Uprights every 0.5, 0.75 tall, with equilateral pointed arches; the next row starts on their points.", [TRACERY, wiki("Perpendicular Gothic")], 36, 2.0, ("window", "arches", "fence")),
    d("gothic-rose", "Little rose windows", "Gothic", (1, 1), rose(), OPENWORK,
      "Wheels of eight round-headed petals about a hub.", "In a ring of diameter 1: a hub of radius 0.13, eight spokes, and a half-circle joining neighbouring spokes 0.33 out.", [wiki("Rose window")], 44, 1.6, ("window", "wheel")),
    d("gothic-curved-triangles", "Curved triangles", "Gothic", (1, S3), curved_triangles(), OPENWORK,
      "Triangles with bowed sides, a shape masons used for small windows, set point to point.",
      "On a grid of equal triangles of side 1, bow the three sides of every upright triangle outward with arcs of radius 1.", [TRACERY, wiki("Reuleaux triangle")], 34, 2.0, ("window", "curved")),
    d("gothic-two-light", "Two-light windows", "Gothic", (1, 1.566), two_light(), OPENWORK,
      "Pairs of lancets under one arch with a ring between their heads: the classic Geometric window.",
      "An equilateral arch of span 1 on uprights 0.7 tall, two arches of span 0.5 inside it, and the ring of radius 0.25 that touches all of them.", [TRACERY], 30, 1.6, ("window", "arches", "fence"), rails=True),
    d("gothic-wavy-parapet", "Wavy parapet", "Gothic", (1, .6),
      [[(0, 0), (1, 0)], curve(lambda t: (t, .3 + .3*sin(2*pi*t)))] + foils(3, .25, .19, .095, .095, 270) + foils(3, .75, .41, .095, .095, 90), OPENWORK,
      "A wave running between two rails with a trefoil in each hollow, like the pierced parapets of English parish churches.",
      "A wave 1 long and 0.6 tall; in each hollow a trefoil of three 0.095 lobes stands on the rail.", [TRACERY, wiki("Parapet")], 48, 1.8, ("parapet", "border", "curved"), rails=True),
]
