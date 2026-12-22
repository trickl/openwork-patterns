"""Greek: keys, scrolls and leaf bands, mostly from vases and mouldings, given rails."""
from math import cos, pi, radians, sin, sqrt

from geometry import *  # noqa: F403
from geometry import S3
from designs.base import *  # noqa: F403
from designs.base import d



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


def palmette():
    out = [[(0, 0), (1, 0)], [(0, 0), (0, .3)], arc(.5, .3, .5, 0, 180), [(.5, 0), (.5, .1)], [(0, .8), (1, .8)]]
    for a in (90, 64, 116, 38, 142, 12, 168):
        s, y = sin(radians(a)), -.2  # the stem is 0.2 below the arch centre
        b = y*s
        reach = -b + sqrt(b*b - (y*y - .25))
        out.append(petal(.5, .1, a, reach, .1 if abs(a - 90) < 60 else .07))
    return out


def egg_dart():
    e = lambda rx, ry, y, a0, a1: [(.3 + rx*cos(radians(a)), y + ry*sin(radians(a))) for a in range(a0, a1 + 1, 6)]
    return [[(0, 0), (.6, 0)], e(.15, .33, .47, 0, 360), e(.23, .72, .8, 180, 360), [(0, 0), (0, .8)], [(-.07, .17), (0, 0), (.07, .17)], [(.3, 0), (.3, .14)]]


def heart(x, y, h, w, up=1):
    """A heart leaf: cleft at (x, y), point h away."""
    side = lambda k: bez((x, y), (x + k*w*.15, y - up*h*.35), (x + k*w*.95, y - up*h*.1), (x + k*w*.55, y + up*h*.55), (x, y + up*h))
    return [side(1), side(-1)]


def lotus():
    base = [[(0, 0), (.5, 0)], petal(.25, .5, 90, .6, .2), petal(.25, .5, 52, .3, .07), petal(.25, .5, 128, .3, .07)]
    return base + [arc(.75, .5, .5, 180, 360)]


def blocks():
    b = [polygon(6, 1/S3, 90)] + [[(0, 0), (cos(radians(a))/S3, sin(radians(a))/S3)] for a in (30, 150, 270)]
    return b + shifted(b, .5, S3/2)


def triglyph():
    out = [[(0, 0), (1, 0)]] + [[(x, 0), (x, .6)] for x in (0, .1, .2, .3)] + [circle(.65, .3, .3)]
    return out + [petal(.65, .3, 45*k, .3, .09) for k in range(8)]


DESIGNS = [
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
    d("greek-palmette", "Palmette", "Greek", (1, .8), palmette(), SURFACE,
      "A fan of seven leaves under a round arch, from the palmette friezes of Greek vases and temples.",
      "A round arch of span 1; seven pointed petals spread from a stem at its foot and touch the arch.", [wiki("Palmette"), wiki("Anthemion")], 50, 1.6, ("border", "leaf"), adapted="The arch and rails tie the leaves together.", rails=True),
    d("greek-egg-and-dart", "Egg and dart", "Greek", (.6, .8), egg_dart(), SURFACE,
      "Eggs in their shells with a dart between each: the best-known enrichment of Ionic mouldings.",
      "An ellipse hung from the upper rail inside a deeper half-ellipse, with an arrow pointing down between neighbours.", [wiki("Egg-and-dart")], 40, 1.8, ("border", "curved"), rails=True),
    d("greek-t-key", "Interlocking T key", "Greek", (1, .5), scaled([[(0, 0), (8, 0)], [(3, 0), (3, 2), (1, 2), (1, 4)], [(7, 4), (7, 2), (5, 2), (5, 0)]], 1/8), SURFACE,
      "Broad T shapes that lock head to foot. Short bars tied at both ends make it one of the stiffer keys.",
      "On a grid of eighths: (3,0) (3,2) (1,2) (1,4), and its mirror (7,4) (7,2) (5,2) (5,0), between rails 4 apart.", [("Meander (art)", WIKI + "Meander_(art)")], 40, 2.0, ("border", "straight"), rails=True),
    d("greek-facing-keys", "Facing keys", "Greek", (1, .5),
      scaled([[(0, 0), (10, 0)], [(1, 0), (1, 4), (4, 4), (4, 2), (2.5, 2)], [(9, 5), (9, 1), (6, 1), (6, 3), (7.5, 3)]], 1/10), SURFACE,
      "Hooked keys rising from the lower rail and dropping from the upper one by turns.",
      "On a grid of tenths: (1,0) (1,4) (4,4) (4,2) (2.5,2), and the same turned half round, between rails 5 apart.", [("Meander (art)", WIKI + "Meander_(art)")], 52, 2.0, ("border", "straight"),
      adapted="Each key is held only at its foot, so it can flex.", rails=True),
    d("greek-lotus-buds", "Lotus buds", "Greek", (.5, 1.1), lotus(), SURFACE,
      "Lotus buds on stems that loop under one neighbour to the next but one, a standard band on black-figure vases.",
      "Pointed buds 0.6 tall every 0.5, with two small leaves. A half-circle of diameter 1 joins the foot of each bud to the next but one.", [wiki("Black-figure pottery")], 40, 1.8, ("border", "leaf"), rails=True),
    d("greek-linked-spirals", "Linked spirals", "Greek", (1, 1),
      [[(0, 0), (1, 0)], spiral(.5, .5, 0, .5, 90, 1.4), spiral(.5, .5, 0, .5, 270, 1.4)], SURFACE,
      "Double spirals filling the height of the band, each wound in from both rails.",
      "Two spirals of 1.4 turns from a shared centre, half a turn apart, ending on the rails above and below.", [wiki("Scroll (art)")], 36, 2.0, ("border", "spiral", "curved"), adapted="Rails were added.", rails=True),
    d("greek-spiral-net", "Spiral net", "Greek", (1, 1), [spiral(.5, .5, .02, .5, 90*k, 1.15) for k in range(4)], SURFACE,
      "Four-armed spirals whose arms run on into the next, covering the whole surface, as on Minoan and Mycenaean walls and ceilings.",
      "Four spirals of 1.15 turns from the centre of a unit square, a quarter turn apart, each ending in the middle of a side.", [wiki("Mycenaean Greece"), wiki("Minoan art")], 42, 1.8, ("spiral", "curved")),
    d("greek-ivy", "Ivy band", "Greek", (1, .8),
      [[(0, 0), (1, 0)], curve(lambda t: (t, .4 + .1*sin(2*pi*t))), [(.75, .3), (.75, .52)], [(.25, .5), (.25, .28)]] + heart(.75, .52, .28, .26) + heart(.25, .28, .28, .26, -1), SURFACE,
      "Heart-shaped ivy leaves either side of a waving stem.",
      "A stem 0.2 tall and 1 long; a heart leaf on a short stalk points to each rail in turn and touches it.", [wiki("Ivy")], 42, 1.8, ("border", "leaf"), adapted="Rails were added, and hold the leaf tips.", rails=True),
    d("greek-triglyph-rosette", "Triglyphs and rosettes", "Greek", (1, .6), triglyph(), SURFACE,
      "Three-channelled blocks alternating with eight-petalled rosettes, as in a Doric frieze.",
      "Four uprights 0.1 apart, then a ring of radius 0.3 holding eight pointed petals.", [wiki("Triglyph"), wiki("Metope")], 56, 1.4, ("border", "floral"), rails=True),
    d("greek-tumbling-blocks", "Tumbling blocks", "Greek", (1, S3), blocks(), SURFACE,
      "Lozenges that read as stacked cubes, an illusion used on Hellenistic floors such as those at Delos.",
      "Hexagons with sides of 0.577; from each centre three lines run to alternate corners.", [wiki("Rhombille tiling")], 32, 1.8, ("straight", "mosaic", "cubes")),
]
