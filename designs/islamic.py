"""Islamic patterns."""
from math import cos, pi, radians, sin, sqrt

from geometry import *  # noqa: F403
from geometry import S3
from designs.base import *  # noqa: F403
from designs.base import d



def twelve():
    base = [star(12, .5, 67.5, 0)]
    s, d = 2*.5*.2679491924, 1/S3
    apo = s/(2*S3)
    base += [star(3, apo, 67.5, 90, .5, d/2), star(3, apo, 67.5, 30, .5, -d/2)]
    return base + shifted(base, .5, S3/2)


def out(x, y, r, a):
    return x + r*cos(radians(a)), y + r*sin(radians(a))


def hexagonal(big, a, other, angle):
    """Big polygons on a triangular grid `a` apart, squares between them and `other`-gons in the gaps."""
    p = [tile(big, 1, 0)]
    for k in (0, 60, 120):
        p.append(tile(4, 1, k, *out(0, 0, a/2, k)))
    for k in (30, 90):
        p.append(tile(other, 1, k, *out(0, 0, a/S3, k)))
    s = scaled(hankin(p, angle), 1/a)
    return s + shifted(s, .5, S3/2)


def with_triangles(x, y, rot):
    return [tile(4, 1, rot, x, y)] + [tile(3, 1, rot + k + 180, *out(x, y, .5 + S3/6, rot + k)) for k in (0, 90, 180, 270)]


def snub(angle):
    a = sqrt(2 + S3)
    return scaled(hankin(with_triangles(0, 0, 15) + with_triangles(a/2, a/2, -15), angle), 1/a)


def twelve_square(angle):
    a = 2 + S3
    return scaled(hankin([tile(12, 1, 0)] + with_triangles(a/2, a/2, 0), angle), 1/a)


def ten():
    """Ten-sided tiles in staggered rows; the gap between four of them is a bow tie."""
    r = 1/(2*sin(pi/10))
    ap = r*cos(pi/10)
    w, h = 4*ap*cos(pi/5), 4*ap*sin(pi/5)
    c = polygon(10, r, 18)[:-1]
    top = [out(0, 0, r, a) for a in (54, 90, 126)] + [out(0, h, r, a) for a in (234, 270, 306)]
    p = [c, [(x + w/2, y + h/2) for x, y in c], top, [(x + w/2, y + h/2) for x, y in top]]
    return (1, h/w), scaled(hankin(p, 72), 1/w)


def bird():
    wave = lambda x, y, a: [(x + t*cos(a) - .17*sin(2*pi*t)*sin(a), y + t*sin(a) + .17*sin(2*pi*t)*cos(a)) for t in (i/20 for i in range(21))]
    return [wave(x, y, radians(a)) for x, y in ((0, 0), (.5, S3/2)) for a in (0, 60, 120)]


def bones():
    e = [(0, 0), (.25, .18), (.75, .18), (1, 0)]
    f = [(-y, x) for x, y in e]
    g = [(x + 1, -y) for x, y in e]
    k = [(y + 1, x) for x, y in e]
    s = [e, f, g, k]
    s += [[(x, 1 - y) for x, y in e], [(y, 1 + x) for x, y in e], [(x + 1, 1 + y) for x, y in e], [(1 - y, 1 + x) for x, y in e]]
    return scaled(s, .5)


def sebka():
    o = []
    for x, y in ((0, 0), (.5, .7)):
        for k in (1, -1):
            for t in (0, 1):
                a, b = (x + k*.25*t, y + .35*t), (x + k*.25*(t + 1), y + .35*(t + 1))
                o.append(bez(a, ((a[0]+b[0])/2 + k*.21, (a[1]+b[1])/2 - .15), b))
    return o


def beads():
    o = []
    for x, y in ((0, 0), (.5, S3/2)):
        o += [circle(x, y, .1), circle(x, y, .04)] + [[(x, y), out(x, y, 1, a)] for a in (0, 60, 120)]
        o += [circle(*out(x, y, .5, a), .035) for a in (0, 60, 120)]
    return o


DESIGNS = [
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

    d("islamic-six-star-net", "Six-pointed star net", "Islamic", (1, S3), hexagonal(6, 1 + S3, 3, 60), OPENWORK,
      "Six-pointed stars linked by squares and triangles set at every tilt.", "Hexagons, squares and triangles of one side, laid 3.4.6.4; from the middle of every side send two lines inward at 60° and join them where they meet.", [BOURGOIN, wiki("Islamic geometric patterns")], 46, 1.6, ("star", "straight")),
    d("islamic-twelve-and-six", "Twelve- and six-pointed stars", "Islamic", (1, S3), hexagonal(12, 3 + S3, 6, 60), OPENWORK,
      "Large twelve-pointed stars ringed by six-pointed ones.", "Twelve-, six- and four-sided tiles of one side, laid 4.6.12; lines at 60° from the middle of every side.", [BOURGOIN, wiki("Islamic geometric patterns")], 48, 1.3, ("star", "straight", "fine")),
    d("islamic-four-star-whirl", "Whirling four-point stars", "Islamic", (1, 1), snub(60), OPENWORK,
      "Small stars turned a little left and right by turns, so the whole field seems to spin.", "Squares and triangles of one side, laid 3.3.4.3.4; lines at 60° from the middle of every side.", [BOURGOIN], 36, 1.6, ("star", "whirl")),
    d("islamic-twelve-on-square", "Twelve-point stars on a square", "Islamic", (1, 1), twelve_square(67.5), OPENWORK,
      "Twelve-pointed stars in straight rows with a small four-pointed star in each gap.", "Twelve-sided tiles on a square grid, each gap filled by a square and four triangles; lines at 67.5° from the middle of every side.", [BOURGOIN], 60, 1.5, ("star", "straight", "fine")),
    d("islamic-ten-point-star", "Ten-point star", "Islamic", ten()[0], ten()[1], OPENWORK,
      "Ten-pointed stars in staggered rows. The five-fold family is the most admired in Persian and Mamluk work.", "Ten-sided tiles in staggered rows, with bow-tie tiles between; lines at 72° from the middle of every side.", [BOURGOIN, wiki("Girih tiles")], 46, 1.3, ("star", "straight")),
    d("islamic-nasrid-bird", "Nasrid bird", "Islamic", (1, S3), bird(), SURFACE,
      "Three-winged whirling shapes locked together, from the tiled dados of the Alhambra.", "A grid of equal triangles of side 1 with each side bent into an S, 0.17 to either hand.", [wiki("Alhambra"), wiki("Zellij")], 34, 2.0, ("curved", "whirl", "tile")),
    d("islamic-nasrid-bone", "Nasrid bone", "Islamic", (1, 1), bones(), SURFACE,
      "Bone shapes laid across and upright by turns, another Alhambra tile pattern.", "A square grid of side 0.5; each side has a shallow bump of 0.09, pushed out of one square and into the next.", [wiki("Alhambra"), wiki("Zellij")], 40, 2.0, ("straight", "tile")),
    d("islamic-sebka", "Sebka net", "Islamic", (1, 1.4), sebka(), OPENWORK,
      "A net of cusped lozenges, as carved in brick on Moorish minarets such as the Giralda in Seville.", "Lozenges 1 wide and 1.4 tall; each side is two scallops, sagging outward and meeting in a cusp.", [wiki("Sebka"), wiki("Giralda")], 34, 1.9, ("curved", "screen")),
    d("islamic-mashrabiya", "Turned beads", "Islamic", (1, S3), beads(), OPENWORK,
      "Beads joined by thin spindles in three directions, like the turned-wood window screens of Cairo.", "A grid of equal triangles of side 1 with a solid bead of radius 0.1 at every corner and a smaller one halfway along each side.", [wiki("Mashrabiya")], 25, 1.6, ("screen", "beads", "stiff")),
]
