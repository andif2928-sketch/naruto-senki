"""Regression checks for the four V15 kits and shared source slot names."""
from pathlib import Path
import plistlib
import sys
import unittest
import xml.etree.ElementTree as ET

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import balance
import narsen_lint
from frame_truepos import load_frames, placed

UNIT = TOOLS.parent / "Resources/Unit"


def actions(hero):
    return ET.parse(UNIT / "Ninja" / hero / (hero + ".xml")).getroot()


class V15RosterTests(unittest.TestCase):
    def test_registered_damaging_kits(self):
        for hero in ("Indra", "Kurotsuchi", "Mangetsu", "Shibi"):
            with self.subTest(hero=hero):
                self.assertIn(hero, narsen_lint.select_heroes_lua())
                self.assertIn(hero, narsen_lint.hero_list_cpp())
                root = actions(hero)
                self.assertEqual(len(root), 13)
                for action in root[:2]:
                    for e in action.iter("e"):
                        self.assertNotIn(e.text, ("setCounter", "addHP"))
                stats = balance.hero_stats(hero)
                for slot in balance.SKILLS:
                    target = balance.target(hero, slot)
                    self.assertLessEqual(abs(balance.effective(stats, slot) - target),
                                         target * balance.TOLERANCE, slot)
                self.assertEqual(len(root[12].findall(".//e[@type='setOugis']")), 1)

    def test_indra_arrow_timing_and_ownership(self):
        def sequence(a):
            return [(e.tag, e.get("type"), e.text if e.get("type") == "setAttackBox" else None)
                    for e in a.find("frame")]
        ult = actions("Indra")[12]
        self.assertEqual(sequence(ult), sequence(actions("SasukeRinnegan")[12]))
        self.assertEqual(ult.findtext(".//e[@type='setMon']"), "IndraArrowImpact")
        impact = ET.parse(UNIT / "Mon/IndraArrowImpact.xml").getroot()
        self.assertEqual(sequence(impact[7]), sequence(ET.parse(
            UNIT / "Mon/SasukeRinneganSakuraBom.xml").getroot()[7]))
        for root in (ult, impact):
            self.assertTrue(all(f.text.startswith("Indra_") and "Sasuke" not in f.text
                                for f in root.iter("f")))
            self.assertTrue(all(e.text.startswith("Audio/Indra/")
                                for e in root.findall(".//e[@type='setSound']")))
        self.assertEqual(list(ult.iter("f"))[-1].text, "Indra_Idle_01")

    def test_indra_silhouette_during_susanoo_fade(self):
        # The graft had Indra filenames but the outgoing caster was baked into the pixels.
        frames = load_frames("Indra")
        sequence = [f.text for f in actions("Indra")[12].iter("f")]

        def silhouette(name):
            sprite, (left, bottom) = placed(frames, name)
            # Compare the fully opaque body in game coordinates, excluding the arrow.
            x, y = round(-left), round(sprite.height + bottom)
            alpha = sprite.getchannel("A").crop((x - 26, y - 85, x + 24, y))
            return {i for i, value in enumerate(alpha.tobytes()) if value == 255}

        self.assertEqual(sequence[-3:], ["Indra_Idle_01", "Indra_Idle_02", "Indra_Idle_01"])
        pose = silhouette("Indra_Idle_01")
        self.assertGreater(len(pose), 1000)
        for name in sequence[-6:-3]:
            with self.subTest(frame=name):
                self.assertLess(len(pose ^ silhouette(name)), 20)

    def test_mangetsu_uses_skill_atlas_for_scroll_opening(self):
        frames = {}
        for p in (UNIT / "Ninja/Mangetsu").glob("*.plist"):
            frames.update(plistlib.loads(p.read_bytes())["frames"])
        for f in list(actions("Mangetsu")[12].iter("f"))[:6]:
            self.assertEqual(frames[f.text]["sourceSize"], "{379,253}")
