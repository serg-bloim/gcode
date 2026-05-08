from dataclasses import astuple

from core.util import XY, Line, unique_points
import itertools

z_high = 5
z_low = 0


def comment(msg):
    return cmd("; " + msg)


def rnd(v):
    return round(v, 2)


def goto(x, y):
    return cmd(f"G01 X{rnd(x)} Y{rnd(y)}")


def cmd(line):
    return line + "\n"


def move_z(z_lvl):
    return cmd(f"G01 Z{rnd(z_lvl)}")


def draw_rect(x0, y0, xmax, ymax):
    code = ""
    code += comment(f"Drawing Rect({x0}, {y0}, {xmax}, {ymax})")
    code += move_z(z_high)
    code += goto(x0, y0)
    code += move_z(z_low)
    code += goto(xmax, y0)
    code += goto(xmax, ymax)
    code += goto(x0, ymax)
    code += goto(x0, y0)
    return code


def fill_rect(x0, y0, xmax, ymax, step, angle):
    x0, y0, xmax, ymax = min(x0, xmax), min(y0, ymax), max(x0, xmax), max(y0, ymax)
    corners = [XY(x0, y0), XY(xmax, y0), XY(xmax, ymax), XY(x0, ymax)]
    borders = [Line.from_2_points(p1, p2) for (p1, p2) in itertools.pairwise(corners + [corners[0]])]

    def in_range(v, low, high, eps=0.01):
        return low - eps < v < high + eps

    def in_rect(p: XY):
        return in_range(p.x, x0, xmax) and in_range(p.y, y0, ymax)

    def get_border_intersections(line: Line):
        return [p for p in (line.intersect(border) for border in borders) if p and in_rect(p)]

    r1 = XY(x0, y0)
    r2 = XY(xmax, ymax)
    rect_center = (r1 + r2) / 2
    original_line:Line = Line.from_point_angle(rect_center, angle)
    shift = 0
    while (True):
        line = original_line.offset(shift)
        xs = unique_points(get_border_intersections(line))
        if len(xs) < 2:
            break
        shift -= step

    trek = []
    first_corner = min(corners, key=lambda p: line.distance(p))
    last_point = first_corner
    while (True):
        shift += step
        line = original_line.offset(shift)
        xs = unique_points(get_border_intersections(line))
        if len(xs) < 2:
            break
        xs.sort(key=lambda p: last_point.distance(p))
        trek += xs
        last_point = xs[1]
    pass
    code = ""
    code += comment(f"Filling Rect({x0}, {y0}, {xmax}, {ymax}) with {angle}° and {step} spacing.")
    code += move_z(z_high)
    xs, ys = astuple(trek[0])
    code += goto(xs, ys)
    code += move_z(z_low)
    for p in trek:
        code += goto(p.x, p.y)
    code += comment(f"Finished filling Rect({x0}, {y0}, {xmax}, {ymax}) with {angle}° and {step} spacing.")
    return code


def preamble():
    return """G21 ; millimeters
G90 ; absolute coordinate
G17 ; XY plane
G94 ; units per minute feed rate mode


G01 F6000
"""
