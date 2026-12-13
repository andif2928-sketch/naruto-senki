"""Regression checks for NSWOS action anchors and chained damage."""
import json
from pathlib import Path
import plistlib
import sys
import unittest
import xml.etree.ElementTree as ET

TOOLS = Path(__file__).resolve().parents[1]
RES = TOOLS.parent / "Resources"
sys.path.insert(0, str(TOOLS))
import balance
from extract_sprites import normalize_frame


class CombatTests(unittest.TestCase):
    def test_malformed_half_pixel_does_not_replace_y(self):
        for offset, x in (("{109-.5,-61}", 109.5), ("{-109.5,-61}", -109.5)):
            frame = {"frame": "{{0,0},{80,90}}", "offset": offset}
            self.assertEqual(normalize_frame(frame)[-2:], (x, 61))

    def test_action_anchors_after_repack(self):
        fixture = TOOLS / "tests/fixtures/nswos_grounded_offsets.json"
        for hero, expected in json.loads(fixture.read_text()).items():
            sheets = (RES / "Unit/Ninja" / hero).glob("*.plist")
            actual = {key: frame["offset"] for sheet in sheets
                      for key, frame in plistlib.loads(sheet.read_bytes())["frames"].items()
                      if key in expected}
            self.assertEqual(actual, expected, hero)

    def test_final_arrow_handoff(self):
        skill = ET.parse(RES / "Unit/Ninja/SasukeRinnegan/SasukeRinnegan.xml").getroot()[12]
        impact = ET.parse(RES / "Unit/Mon/SasukeRinneganFinalArrowImpact.xml").getroot()[7]
        self.assertEqual([e.text for e in skill.findall(".//e[@type='setMon']")],
                         ["SasukeRinneganFinalArrowImpact"])
        for action, indices in ((skill, range(1, 21)), (impact, range(21, 27))):
            self.assertEqual([f.text for f in action.iter("f")],
                             [f"SasukeRinnegan_FinalArrow_{i:02d}" for i in indices])
        self.assertEqual(balance.hero_stats("SasukeRinnegan")["skill05"]["dmg"], 9684)

    def test_burn_is_one_budget_per_cast(self):
        self.assertEqual(balance.burn_damage([("setAttackBox", "ob_hit")] * 5), 1000)
        self.assertEqual(balance.hero_stats("Tenten")["skill05"]["dmg"], 6000)

    def test_control_in_nested_entities(self):
        self.assertTrue(balance.has_control("NarutoRikudou", "skill05"))
        self.assertEqual(balance.summon_damage("NarutoRikudouSansyoBlue"), 1353 * 7 + 250 * 4)
        self.assertTrue(balance.has_control("Tenten", "skill02"))
        self.assertFalse(balance.control_hits([("setAttackBox", "f_hit")]))

    def test_same_studio_splash(self):
        self.assertEqual((RES / "zakume.png").read_bytes(),
                         (RES / "UI/NSWOS/title/studio.png").read_bytes())
