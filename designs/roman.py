"""Roman: pierced screens, railings, and pavement patterns that work as openwork."""
from math import cos, pi, radians, sin, sqrt

from geometry import *  # noqa: F403
from geometry import S3
from designs.base import *  # noqa: F403
from designs.base import d



def lozenge_star():
    e = [(cos(radians(45*k)), sin(radians(45*k))) for k in range(9)]
    out = []
    for k in range(8):
        tip = (e[k][0] + e[k+1][0], e[k][1] + e[k+1][1])
        out += [[(0, 0), e[k], tip, e[k+1]]]
    return scaled(out, 1/(2 + sqrt(2)))


def wheel():
    ray = lambda a: [(.5 + r*cos(radians(a)), .5 + r*sin(radians(a))) for r in (.14, .5)]
    return [circle(.5, .5, .5), circle(.5, .5, .14)] + [ray(45*k) for k in range(8)]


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
    d("roman-lozenge-panel", "Lozenge panel", "Roman", (1, .7),
      [[(0, 0), (1, 0)], [(0, 0), (0, .7)], [(.5, 0), (1, .35), (.5, .7), (0, .35), (.5, 0)], circle(.5, .35, .14), [(0, .35), (.36, .35)], [(.64, .35), (1, .35)]], OPENWORK,
      "An oblong bay with a lozenge touching all four sides and a ring at its heart, a common layout for parapet panels.",
      "A 1 x 0.7 rectangle, a lozenge joining the middles of its sides, and a ring of radius 0.14 tied left and right.", [SCREEN], 46, 2.2, ("parapet", "screen", "stiff")),
    d("roman-pelta", "Pelta shields", "Roman", (1, 1),
      [arc(.5, 0, .5, 0, 180), arc(.25, 0, .25, 0, 180), arc(.75, 0, .25, 0, 180), arc(0, .5, .5, 0, 90), arc(1, .5, .5, 90, 180), arc(.25, .5, .25, 0, 180), arc(.75, .5, .25, 0, 180)], SURFACE,
      "Crescent shields, called peltae, packed edge to edge. A favourite of Roman mosaic floors.",
      "Over every half-circle of diameter 1 draw two half-circles of diameter 0.5 on the same base. Each row is half a tile up and across from the last.", [wiki("Pelta")], 32, 1.8, ("curved", "mosaic")),
    d("roman-octagon-square", "Octagons and squares", "Roman", (1, 1), [polygon(8, .5411961, 22.5, .5, .5)], OPENWORK,
      "Octagons with small squares in the gaps: a plain, strong grid used for pavements, coffered ceilings and grilles.",
      "A regular octagon 1 across in every unit square.", [wiki("Truncated square tiling")], 24, 2.0, ("straight", "simple")),
    d("roman-crossing-octagons", "Crossing octagons", "Roman", (1, 1), [polygon(8, .7, 22.5, .5, .5)], SURFACE,
      "Octagons large enough to overlap, which makes squares, long hexagons and small crosses. The scheme is widespread in late Roman mosaic.",
      "A regular octagon with corners 0.7 from its centre in every unit square, so that neighbours overlap.", [wiki("Roman mosaic")], 34, 1.8, ("straight", "mosaic")),
    d("roman-honeycomb-ring", "Ringed honeycomb", "Roman", (1, S3),
      (lambda b: b + shifted(b, .5, S3/2))([polygon(6, 1/S3, 90), circle(0, 0, .22)] + [[(.22*cos(radians(a)), .22*sin(radians(a))), (.5*cos(radians(a)), .5*sin(radians(a)))] for a in (0, 120, 240)]), SURFACE,
      "Hexagons with a ring held in each on three spokes.", "A honeycomb of hexagons 1 across; in each, a ring of radius 0.22 tied to alternate sides.", [wiki("Roman mosaic")], 28, 1.8, ("honeycomb",),
      adapted="The spokes were added to hold the rings."),
    d("roman-guilloche", "Guilloche", "Roman", (1, .5),
      [curve(lambda t: (t, .25 + .25*cos(2*pi*t))), curve(lambda t: (t, .25 - .25*cos(2*pi*t))), [(0, 0), (1, 0)], circle(0, .25, .11), circle(.5, .25, .11),
       [(.11, .25), (.39, .25)], [(.61, .25), (.89, .25)]], SURFACE,
      "Two twisted bands with an eye in every loop, the standard border of Roman mosaics.",
      "Two mirrored waves 0.5 tall and 1 long; a ring of radius 0.11 in each loop, tied along the middle.", [wiki("Guilloché", "Guilloch%C3%A9")], 40, 1.8, ("border", "curved"), adapted="The ties between the eyes were added.", rails=True),
    d("roman-bath-window", "Bath-house window", "Roman", (1, .5),
      [arc(.5, 0, .5, 0, 180), [(0, 0), (1, 0)], [(1/3, 0), (1/3, .4714)], [(2/3, 0), (2/3, .4714)]], OPENWORK,
      "The half-round window split by two uprights that lit the great Roman baths, repeated as a frieze.",
      "A half-circle of diameter 1 on a rail, with uprights at one third and two thirds.", [wiki("Thermal window")], 40, 2.0, ("arches", "border", "window"), rails=True),
    d("roman-bossed-lattice", "Bossed lattice", "Roman", (1, 1),
      [[(.095, .095), (.405, .405)], [(.595, .595), (.905, .905)], [(.095, .905), (.405, .595)], [(.595, .405), (.905, .095)], circle(.5, .5, .134), circle(0, 0, .134)], OPENWORK,
      "A diagonal lattice with an open ring at every crossing, after bronze and marble grilles with bosses.",
      "Diagonal lines between rings of radius 0.134 set at the corners and the middle of every unit square.", [SCREEN], 34, 2.2, ("railing", "screen", "lattice")),
    d("roman-wheels", "Wheel screen", "Roman", (1, 1), wheel(), OPENWORK,
      "Eight-spoked wheels, each touching the next.", "A ring of diameter 1, a hub of radius 0.14 and eight spokes in every unit square.", [SCREEN], 36, 1.8, ("wheel", "curved", "stiff")),
    d("roman-lozenge-star", "Star of eight lozenges", "Roman", (1, 1), lozenge_star(), SURFACE,
      "Eight lozenges meeting in a star, a scheme seen in mosaic floors all over the empire.",
      "Eight lozenges of side 0.2929 with 45° points around a centre, repeated on a unit square grid.", [wiki("Roman mosaic")], 40, 1.8, ("star", "straight", "mosaic")),
]
