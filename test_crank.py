import math
import unittest
from crank import pose, frame


class Mechanics(unittest.TestCase):
    def test_rigid_links(self):
        for degree in range(361):
            x, y, h = pose(math.radians(degree))
            self.assertAlmostEqual(math.hypot(x, y), 40)
            self.assertAlmostEqual(math.hypot(x, h-y), 145)

    def test_stroke(self):
        self.assertAlmostEqual(pose(0)[2]-pose(math.pi)[2], 80)

    def test_impossible_link(self):
        with self.assertRaises(ValueError):
            pose(0, 50, 45)

    def test_captions(self):
        for i in range(5):
            en, hi = [frame(i/5, lang, 360) for lang in ('en','hi')]
            self.assertEqual(en.size, (360,640))
            self.assertNotEqual(en.tobytes(), hi.tobytes())
