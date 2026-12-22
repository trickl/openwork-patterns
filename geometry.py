"""Small helpers for drawing one repeat of a pattern as centre-lines, in tile units."""
from math import atan2, cos, degrees, hypot, pi, radians, sin, sqrt, tan

S3 = sqrt(3)


def arc(cx, cy, r, a0, a1, step=6):
    n = max(2, round(abs(a1 - a0) / step))
    return [(cx + r*cos(radians(a0 + (a1-a0)*i/n)), cy + r*sin(radians(a0 + (a1-a0)*i/n))) for i in range(n + 1)]


def circle(cx, cy, r):
    return arc(cx, cy, r, 0, 360)


def quatrefoil(cx, cy, d, r):
    """Four lobes of radius r centred d from the middle, each cut where it meets its neighbours."""
    t = (d + sqrt(2*r*r - d*d)) / 2
    a = degrees(atan2(t, t - d))
    return [arc(cx + d*cos(radians(q)), cy + d*sin(radians(q)), r, q - a, q + a) for q in (0, 90, 180, 270)]


def curve(f, n=48):
    return [f(i / n) for i in range(n + 1)]


def star(n, apothem, angle, rot=0.0, cx=0.0, cy=0.0):
    """Hankin's 'polygons in contact': a star in a regular n-gon, its lines leaving the middle
    of each side at `angle` degrees to that side. Neighbouring polygons join up by themselves."""
    p, th = pi/n, radians(angle)
    t = apothem*tan(p) / (cos(th) + sin(th)*tan(p))
    rho = hypot(apothem - t*sin(th), t*cos(th))
    pts = []
    for k in range(n):
        a = radians(rot) + 2*k*p
        pts += [(cx + apothem*cos(a), cy + apothem*sin(a)), (cx + rho*cos(a + p), cy + rho*sin(a + p))]
    return pts + pts[:1]


def polygon(n, r, rot=0.0, cx=0.0, cy=0.0):
    return [(cx + r*cos(radians(rot) + 2*pi*k/n), cy + r*sin(radians(rot) + 2*pi*k/n)) for k in range(n + 1)]


def shifted(strokes, dx, dy):
    return [[(x + dx, y + dy) for x, y in s] for s in strokes]


def triangles():
    """The four triangles of a 1 x sqrt(3) repeat of the triangular grid."""
    h = S3/2
    up, down = [(0, 0), (1, 0), (.5, h)], [(.5, h), (1.5, h), (1, 0)]
    return [up, down, [(x + .5, y + h) for x, y in up], [(x + .5, y + h) for x, y in down]]
