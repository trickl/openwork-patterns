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


def foils(n, cx, cy, d, r, rot=90):
    """n lobes of radius r centred d from the middle, each cut where it meets its neighbours."""
    p = pi/n
    rho = d*cos(p) + sqrt(r*r - (d*sin(p))**2)
    a = degrees(atan2(rho*sin(p), rho*cos(p) - d))
    return [arc(cx + d*cos(radians(q)), cy + d*sin(radians(q)), r, q - a, q + a) for q in (rot + 360*k/n for k in range(n))]


def bez(*p, n=20):
    """A Bezier curve through any number of control points."""
    out = []
    for i in range(n + 1):
        q = list(p)
        while len(q) > 1:
            q = [((1-i/n)*a[0] + i/n*b[0], (1-i/n)*a[1] + i/n*b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out


def spiral(cx, cy, r0, r1, end, turns, way=1):
    """A spiral growing from r0 to r1, finishing at angle `end`; way=1 winds anticlockwise."""
    n = max(12, int(abs(turns)*32))
    f = lambda t: (r0 + (r1-r0)*t, radians(end - way*360*turns*(1-t)))
    return [(cx + f(i/n)[0]*cos(f(i/n)[1]), cy + f(i/n)[0]*sin(f(i/n)[1])) for i in range(n + 1)]


def petal(x, y, angle, length, width):
    """A closed pointed petal from (x, y)."""
    c, s = cos(radians(angle)), sin(radians(angle))
    at = lambda u, v: (x + u*c - v*s, y + u*s + v*c)
    side = lambda w: bez(at(0, 0), at(length*.35, w), at(length*.75, w), at(length, 0), n=14)
    return side(width*.67) + side(-width*.67)[::-1]


def flip_x(strokes, about=.5):
    return [[(2*about - x, y) for x, y in s] for s in strokes]


def flip_y(strokes, about=.5):
    return [[(x, 2*about - y) for x, y in s] for s in strokes]


def scaled(strokes, k, ky=None):
    return [[(x*k, y*(ky or k)) for x, y in s] for s in strokes]


def turned(strokes, angle, cx=0, cy=0):
    c, s = cos(radians(angle)), sin(radians(angle))
    return [[(cx + (x-cx)*c - (y-cy)*s, cy + (x-cx)*s + (y-cy)*c) for x, y in q] for q in strokes]


def tile(n, side, rot=0.0, cx=0.0, cy=0.0):
    """Corners of a regular polygon by its side; `rot` is the direction of one side's middle."""
    return polygon(n, side/(2*sin(pi/n)), rot + 180/n, cx, cy)[:-1]


def hankin(polygons, angle):
    """Hankin's method for any polygons: from the middle of each side send two lines inward at
    `angle` degrees to the side; join them in pairs where they meet, shortest first."""
    out = []
    for poly in polygons:
        n, rays = len(poly), []
        area = sum(poly[i][0]*poly[(i+1) % n][1] - poly[(i+1) % n][0]*poly[i][1] for i in range(n))
        p = poly if area > 0 else poly[::-1]
        for i in range(n):
            (ax, ay), (bx, by) = p[i], p[(i+1) % n]
            along = atan2(by - ay, bx - ax)
            for a in (along + radians(angle), along + pi - radians(angle)):
                rays.append((i, (ax+bx)/2, (ay+by)/2, cos(a), sin(a)))
        pairs = []
        for i, (e, x, y, u, v) in enumerate(rays):
            for j in range(i + 1, len(rays)):
                e2, x2, y2, u2, v2 = rays[j]
                det = u*v2 - v*u2
                if e == e2:
                    continue
                if abs(det) < 1e-9:
                    gap = hypot(x2-x, y2-y)
                    if abs((x2-x)*v - (y2-y)*u) < 1e-6 and (x2-x)*u + (y2-y)*v > 0:
                        pairs.append((gap, i, j, ((x+x2)/2, (y+y2)/2)))
                    continue
                t = ((x2-x)*v2 - (y2-y)*u2)/det
                w = ((x2-x)*v - (y2-y)*u)/det
                if t > 1e-6 and w > 1e-6:
                    pairs.append((t + w, i, j, (x + t*u, y + t*v)))
        used = set()
        for _, i, j, q in sorted(pairs):
            if i not in used and j not in used:
                used |= {i, j}
                out.append([rays[i][1:3], q, rays[j][1:3]])
    return out


def knot(px, py, across=(), upright=()):
    """Celtic knotwork as Romilly Allen explains it: a plait with some crossings broken.
    Crossings sit at (x, y) with x + y odd on a px by py grid. At one listed in `across` the cords
    turn back above and below; in `upright`, left and right."""
    out, h = [], .5
    across, upright = set(across), set(upright)
    for x in range(px):
        for y in range(py):
            if (x + y) % 2 == 0:
                continue
            nw, ne, sw, se, c = (x-h, y+h), (x+h, y+h), (x-h, y-h), (x+h, y-h), (x, y)
            if (x, y) in across:
                out += [bez(sw, c, se, n=10), bez(nw, c, ne, n=10)]
            elif (x, y) in upright:
                out += [bez(sw, c, nw, n=10), bez(se, c, ne, n=10)]
            else:
                out += [[sw, ne], [nw, se]]
    return scaled(out, 1/px)


def ribbons(px, py, across=(), upright=(), w=.2):
    """The same knots as `knot`, with each cord drawn as a flat ribbon by its two edges. Ribbons pass
    over and under by turns; the edges of the one below stop at the one above, which joins them."""
    from shapely.geometry import LineString
    out, h, across, upright = [], .5, set(across), set(upright)
    edges = lambda pts: [LineString(pts).offset_curve(s*w) for s in (1, -1)]
    for x in range(px):
        for y in range(py):
            if (x + y) % 2 == 0:
                continue
            nw, ne, sw, se, c = (x-h, y+h), (x+h, y+h), (x-h, y-h), (x+h, y-h), (x, y)
            if (x, y) in across:
                got = edges(bez(sw, c, se, n=10)) + edges(bez(nw, c, ne, n=10))
            elif (x, y) in upright:
                got = edges(bez(sw, c, nw, n=10)) + edges(bez(se, c, ne, n=10))
            else:
                a, b = ([sw, ne], [nw, se]) if x % 2 else ([nw, se], [sw, ne])
                over = LineString(a).buffer(w, cap_style="flat")
                got = edges(a) + [g for e in edges(b) for g in e.difference(over).geoms]
            out += [list(g.coords) for g in got]
    return scaled(out, 1/px)


def c_scroll(x, y, half, r, turns=1.4, side=1, r0=.0):
    """A C: an upright of length 2*half at x, curling into a spiral of radius r at each end."""
    cx = x + side*r
    end, way = (180, 1) if side > 0 else (0, -1)
    top = spiral(cx, y + half, r0, r, end, turns, way)
    return top + spiral(cx, y - half, r0, r, end, turns, -way)[::-1]


def s_scroll(x, y, half, r, turns=1.4, side=1, r0=.0):
    """An S centred on (x, y): spirals of radius r above and below, curling opposite ways."""
    end, end2 = (180, 0) if side > 0 else (0, 180)
    k = -side*r
    top = spiral(x, y + half, r0, r, end, turns, side)
    return top + bez((x + k, y + half), (x + k, y), (x - k, y), (x - k, y - half))[1:-1] + spiral(x, y - half, r0, r, end2, turns, side)[::-1]


def triangle_grid(fill):
    """Equal triangles of side 1 over a 1 x root-3 repeat, each filled by fill(corners)."""
    out = []
    for x, y in ((0, 0), (.5, S3/2)):
        a, b, c, e = (x, y), (x+1, y), (x+.5, y+S3/2), (x+1.5, y+S3/2)
        out += [[a, b, c, a]] + fill((a, b, c)) + fill((b, e, c))
    return out
