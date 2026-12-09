import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

class IconTests(unittest.TestCase):
    def test_bundled_icons(self):
        root = Path(__file__).resolve().parents[1] / 'universalcalculator/icons'
        names = 'clear quit copy paste compute about mode0 mode1 angle0 angle1'.split()
        for name in names:
            with self.subTest(name=name):
                svg = ET.parse(root / (name + '.svg')).getroot()
                self.assertEqual(svg.tag, '{http://www.w3.org/2000/svg}svg')
                self.assertEqual(svg.attrib['viewBox'], '0 0 32 32')
        self.assertIn('CC0', (root / 'LICENSE.txt').read_text())
