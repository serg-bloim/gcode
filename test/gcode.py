import unittest
from pathlib import Path

from core.gcode import preamble
from core.util import Line, XY
from func.calibrate import calibrate_rect


class MyTestCase(unittest.TestCase):
    def test_calibrate(self):
        code = preamble()
        code += calibrate_rect(0, 0, 200, 100)
        Path("output.gc").write_text(code)
        print(code)

    def test_line(self):
        line = Line.from_point_angle(XY(0,0), 45)
        print(line)


if __name__ == '__main__':
    unittest.main()
