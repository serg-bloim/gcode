import dataclasses
import math
from dataclasses import astuple
from typing import Type, Iterable


@dataclasses.dataclass
class XY:
    x: float
    y: float

    def __sub__(self, other):
        return XY(other.x - self.x, other.y - self.y)

    def __add__(self, other):
        return XY(other.x + self.x, other.y + self.y)

    def __truediv__(self, other):
        return XY(self.x / other, self.y / other)

    def distance(self, other):
        dx, dy = astuple(self - other)
        return math.sqrt(dx * dx + dy * dy)


@dataclasses.dataclass
class Line:
    a: float
    b: float
    c: float

    @staticmethod
    def from_2_points(p1: XY, p2: XY):
        a = p2.y - p1.y
        b = p1.x - p2.x
        c = p1.y * (p2.x - p1.x) - p1.x * (p2.y - p1.y)
        return Line(a, b, c)

    @staticmethod
    def from_point_angle(p: XY, a: float):
        return Line.from_point_slope(p, math.tan(math.radians(a)))

    @staticmethod
    def from_point_slope(p, m: float):
        x1, y1 = dataclasses.astuple(p)
        return Line(m, -1, y1 - m * x1)

    def intersect(self, other):
        a1, b1, c1 = astuple(self)
        a2, b2, c2 = astuple(other)
        try:
            return XY((b1 * c2 - b2 * c1) / (a1 * b2 - a2 * b1), (a2 * c1 - a1 * c2) / (a1 * b2 - a2 * b1))
        except:
            return None

    def distance(self, p: XY):
        a, b, c = astuple(self)
        return (a * p.x + b * p.y + c) / math.sqrt(a * a + b * b)

    def offset(self, offset):
        a, b, c = astuple(self)
        m = math.sqrt(a * a + b * b)
        return Line(a / m, b / m, c / m - offset)


def unique_points(points: Iterable[XY], eps=0.0001):
    res = []
    for c in points:
        if not any(True for p in res if c.distance(p) < eps):
            res.append(c)
    return res
