from core.gcode import draw_rect, fill_rect, move_z, z_high


def calibrate_rect(x0, y0, xmax, ymax):
    res = ""
    res += draw_rect(x0, y0, xmax, ymax)
    res += fill_rect(x0, y0, xmax, ymax, 10, 45)
    res += fill_rect(x0, y0, xmax, ymax, 10, -45)
    res += move_z(z_high)
    return res
