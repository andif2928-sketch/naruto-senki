"""Check the rendered baseline, including the alternate attack granted by Shino S1."""
from pathlib import Path
import sys
import unittest
import xml.etree.ElementTree as ET

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from frame_truepos import NINJA, load_frames, placed


class KitGroundingTest(unittest.TestCase):
    def test_foot_contact(self):
        for hero in ('Hanzo', 'Momoshiki', 'Shino'):
            frames = load_frames(hero)
            unit = ET.parse(Path(NINJA) / hero / (hero + '.xml'))
            slots = ['Idle', 'nAttack']
            if hero == 'Shino':
                slots.extend(['skill10', 'skill05'])
            for slot in slots:
                keys = [node.text for node in unit.findall(f"action[@name='{slot}']/frame/f")]
                self.assertTrue(keys)
                for key in dict.fromkeys(keys):
                    with self.subTest(hero=hero, slot=slot, frame=key):
                        image, (left, bottom) = placed(frames, key)
                        if hero == 'Hanzo' and slot == 'nAttack':
                            # Scythe and glow can extend below the sandal.
                            row = int(image.height + bottom - 1)
                            self.assertTrue(0 <= row < image.height)
                            self.assertTrue(any(
                                image.getpixel((x, row)) == (15, 14, 23, 255)
                                for x in range(image.width) if abs(left + x) < 40
                            ))
                        else:
                            self.assertEqual(bottom + image.height - image.getbbox()[3], 0)
