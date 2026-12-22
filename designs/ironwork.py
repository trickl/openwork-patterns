"""Ironwork: railings and grilles, mostly from two old books of plates."""
from math import cos, pi, radians, sin, sqrt

from geometry import *  # noqa: F403
from geometry import S3
from designs.base import *  # noqa: F403
from designs.base import d

WICKERSHAM = ("J. B. Wickersham, Victorian Ironwork catalogue, 1857", "https://archive.org/details/john-b.-wickersham-18570001")
KENT = ("W. W. Kent, Architectural Wrought-Iron, 1888", "https://archive.org/details/architecturalwro00kentuoft")


def boss(x, y, r=.05):
    """A flower-shaped collar: four small lobes round a solid middle."""
    return foils(4, x, y, r, r*.75, 45) + [circle(x, y, r*.35)]


def bowed(h, w=.25):
    """Rods that sway apart and together, touching their neighbours h apart."""
    return [[(k*w*2 + s*w*(.5 + .5*cos(pi*t/10)), t/20*2*h) for t in range(21)] for k in range(2) for s in (1, -1)]


def link_ring():
    o = [[(0, 0), (1, 0)], [(0, 1), (1, 1)]]
    cap = lambda x, w, b, t: arc(x, t - w, w, 0, 180) + arc(x, b + w, w, 180, 360) + [(x + w, t - w)]
    return o + [cap(.25, .16, 0, 1), cap(.75, .16, 0, 1), circle(.5, .5, .2), circle(0, .5, .2), circle(.5, .5, .09), circle(0, .5, .09), [(.3, .5), (.41, .5)], [(.59, .5), (.7, .5)], [(-.2, .5), (-.09, .5)], [(.09, .5), (.2, .5)]]


def hearts():
    o = [[(0, 0), (1, 0)], [(0, 0), (0, .8)]]
    top = spiral(.72, .52, .0, .2, 0, 1.3, -1)
    side = top[:] + bez((.92, .52), (.92, .25), (.62, .16), (.5, .0))
    return o + [side] + flip_x([side])


def tree():
    o = [[(0, 0), (0, .5)], [(.5, 0), (.5, .5)]]
    s = bez((.5, .0), (.5, .16), (.62, .1), (.8, .1)) + spiral(.8, .27, .0, .17, 270, 1.35, -1)[::-1]
    s = bez((.5, -.1), (.52, .08), (.68, .1), (.8, .1)) + spiral(.8, .27, .0, .17, 270, 1.35, -1)[::-1]
    return o + [s] + flip_x([s])


def four_c():
    c = c_scroll(0, 0, .17, .15, 1.25)
    o = [[(0, 0), (1, 0)], [(0, 0), (0, 1)], circle(.5, .5, .12)]
    for a in (0, 90, 180, 270):
        o += turned([[(x + .02, y + .5) for x, y in c], [(0, .5), (.38, .5)]], a, .5, .5)
    return o


def pickets():
    o = [[(0, 0), (.5, 0)], [(0, 1.1), (.5, 1.1)], [(0, .75), (.5, .75)], circle(.25, .925, .175)]
    for x in (0, .25):
        o += [[(x, 0), (x, .75)], petal(x, .5, 90, .25, .07), petal(x, 0, 90, .16, .06)]
    return o


DESIGNS = [
    d("ironwork-curved-diamonds", "Curved diamonds", "Ironwork", (1, 1),
      [bez((.5, 0), (.5, .4), (1, .5)), bez((.5, 1), (.5, .6), (1, .5)), bez((.5, 0), (.5, .4), (0, .5)), bez((.5, 1), (.5, .6), (0, .5))] + boss(0, .5, .075) + boss(.5, 0, .075) + boss(1, .5, .075) + boss(.5, 1, .075), OPENWORK,
      "Rods curving between flower-shaped collars to leave four-pointed stars, from a New York foundry's cemetery railings.", "In each unit square four curves join the middles of the sides, bent towards the centre; a four-lobed collar sits on each join.", [WICKERSHAM], 32, 1.9, ("fence", "railing", "curved")),
    d("ironwork-bowed-rods", "Bowed rods", "Ironwork", (1, 1.1), bowed(.55) + [c for x in (0, .5, 1) for c in boss(x, .55, .065)] + [c for x in (.25, .75) for c in boss(x, 0, .065) + boss(x, 1.1, .065)], OPENWORK,
      "Upright rods that swing together and apart, collared where they meet. The catalogue calls it the pattern most generally used.", "Rods sway 0.25 to each side every 1.1, mirrored in pairs, with a four-lobed collar at every meeting.", [WICKERSHAM], 34, 1.8, ("fence", "railing", "curved")),
    d("ironwork-long-ovals", "Long loops", "Ironwork", (.5, 1.2),
      [[(0, 0), (.5, 0)], arc(.25, .97, .23, 0, 180) + arc(.25, .23, .23, 180, 360) + [(.48, .97)], arc(.25, .95, .11, 0, 180) + arc(.25, .25, .11, 180, 360) + [(.36, .95)], [(.25, 0), (.25, .14)], [(.25, 1.06), (.25, 1.2)], [(-.02, .6), (.14, .6)], [(.36, .6), (.52, .6)]], OPENWORK,
      "A row of long round-ended loops, one inside the other, for stairs and area railings.", "Loops 0.46 x 1.2 every 0.5, touching the rails; in each a loop 0.22 wide is tied on four sides.", [WICKERSHAM], 36, 1.8, ("fence", "railing"), adapted="The inner ties were added.", rails=True),
    d("ironwork-links-and-rings", "Links and rings", "Ironwork", (1, 1), link_ring(), OPENWORK,
      "Upright links threaded through a row of double rings.", "Links 0.32 wide between rails 1 apart, every 0.5; between them rings of radius 0.2 overlap the links, each holding a smaller ring.", [WICKERSHAM], 46, 1.8, ("fence", "railing", "curved"), rails=True),
    d("ironwork-c-scrolls", "C-scroll grille", "Ironwork", (.5, .62),
      [[(0, 0), (0, .62)], [(0, 0), (.5, 0)], c_scroll(0, .31, .15, .125, 1.3), c_scroll(.5, .31, .15, .125, 1.3, -1)], OPENWORK,
      "Pairs of C-scrolls back to back on every upright, after the medieval chancel railing at Chichester Cathedral.", "Uprights every 0.5 and rails every 0.62; on both sides of each upright a C 0.3 tall ends in spirals of radius 0.125.", [KENT], 56, 1.5, ("grille", "scroll", "curved"), adapted="Cross rails were added.", rails=True),
    d("ironwork-s-scrolls", "S-scroll grille", "Ironwork", (.6, .8),
      [[(0, 0), (0, .8)], s_scroll(.15, .4, .21, .15, 1.3), s_scroll(.45, .4, .21, .15, 1.3, -1), [(0, 0), (.6, 0)]], OPENWORK,
      "Mirrored S-scrolls between uprights, a stock figure of the smith's trade.", "Uprights every 0.6; between them two mirrored S-scrolls with spirals of radius 0.15, touching each other and the uprights.", [KENT, wiki("Wrought iron")], 48, 1.5, ("grille", "scroll", "curved"), rails=True),
    d("ironwork-hearts", "Heart scrolls", "Ironwork", (1, .8), hearts(), OPENWORK,
      "Two scrolls springing from one point and curling in to make a heart in every bay.", "In each 1 x 0.8 bay two mirrored lines rise from the middle of the rail and end in spirals of radius 0.2.", [KENT], 44, 1.7, ("grille", "scroll", "curved"), adapted="The scrolls are widened to touch.", rails=True),
    d("ironwork-branching-scrolls", "Branching scrolls", "Ironwork", (1, .5), tree(), OPENWORK,
      "Scrolls branching left and right from an upright stem, one above another, as on the grilles of Beziers Cathedral.", "A stem at 0.5 and uprights at each side; every 0.5 a pair of branches leaves the stem and curls into spirals of radius 0.17.", [KENT], 48, 1.6, ("grille", "scroll", "leaf")),
    d("ironwork-four-scroll-panel", "Four-scroll panel", "Ironwork", (1, 1), four_c(), OPENWORK,
      "Square panels with a C-scroll on each side and a ring in the middle.", "In each unit square four C-scrolls 0.34 tall stand on the sides, with a strut from each to a ring of radius 0.12.", [KENT], 46, 1.6, ("grille", "scroll", "window")),
    d("ironwork-ring-frieze", "Pickets with a ring frieze", "Ironwork", (.5, 1.1), pickets(), OPENWORK,
      "Plain pickets with leaf points at head and foot under a band of rings: the everyday town railing.", "Pickets every 0.25, 0.75 tall, with a pointed leaf at each end; above them rings of radius 0.175 between two rails.", [WICKERSHAM], 42, 1.6, ("fence", "railing", "border"), rails=True),
]
