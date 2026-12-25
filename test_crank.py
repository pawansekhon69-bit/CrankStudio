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


class Drives(unittest.TestCase):
    def test_pitch_velocities(self):
        from drives import motion
        for angle in range(360):
            a, b = motion('gears', math.radians(angle))
            self.assertAlmostEqual(144*a, -288*b)

    def test_rack_reverses(self):
        from drives import motion
        for sign in (-1,1):
            angle, travel = motion('rack', sign*math.pi/2)
            self.assertAlmostEqual(travel/4, -sign*37.8)
            self.assertAlmostEqual(travel, -180*angle)

    def test_yoke_path(self):
        from drives import motion
        for degree in range(360):
            x, y = motion('yoke', math.radians(degree))
            self.assertAlmostEqual(math.hypot(x,y), 190)
            self.assertLessEqual(abs(x)+36,271)

    def test_lesson_frames(self):
        from drives import LESSONS, draw_drive
        from crank import font
        for scene in LESSONS:
            for step in range(4):
                a,b = [draw_drive(scene,step/4,lang,360,5,font)
                       for lang in ('hi','en')]
                self.assertEqual(a.size,(360,640))
                self.assertNotEqual(a.tobytes(),b.tobytes())

    def test_colab_sources(self):
        from pathlib import Path
        import json
        root = Path(__file__).parent
        cells = json.loads((root/'CrankStudio.ipynb').read_text())['cells']
        for index, name in [(2,'drives.py'),(3,'crank.py')]:
            self.assertEqual(''.join(cells[index]['source']),
                             '%%writefile '+name+'\n'+(root/name).read_text())
