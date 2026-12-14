"""Regression checks for the December 14 kits and the Adult Rasengan."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

RES = Path(__file__).resolve().parents[2] / "Resources"


def hero(name):
    return ET.parse(RES / "Unit/Ninja" / name / (name + ".xml")).getroot()


class KitTest(unittest.TestCase):
    def test_hanzo_spawns_owned_effects(self):
        unit = hero("Hanzo")
        summons = {e.text for e in unit.findall(".//e[@type='setMon']")}
        self.assertEqual(summons, {"HanzoSalamander", "HanzoBunshin", "HanzoBom", "HanzoFog"})
        for name in summons:
            mon = ET.parse(RES / "Unit/Mon" / (name + ".xml")).getroot()
            self.assertEqual(mon[0].find("data/p[@type='behaviour']").text, "Effect")
            self.assertEqual(mon[7].find("frame")[-1].get("type"), "setDetonation")
            self.assertNotIn("Tsunade", ET.tostring(mon, encoding="unicode"))

    def test_hanzo_single_bunshin_after_smoke(self):
        cast = list(hero("Hanzo")[9].find("frame"))
        hits = [i for i, e in enumerate(cast) if e.get("type") == "setAttackBox"]
        clones = [i for i, e in enumerate(cast) if e.text == "HanzoBunshin"]
        self.assertEqual(len(hits), 11)
        self.assertEqual(len(clones), 1)
        self.assertGreater(clones[0], hits[-1])
        clone = ET.parse(RES / "Unit/Mon/HanzoBunshin.xml").getroot()
        self.assertFalse(clone[0].findall("frame/e"))
        self.assertEqual(len(clone[7].findall("frame/e[@type='setAttackBox']")), 4)

    def test_momoshiki_transforms_after_last_hit(self):
        cast = hero("Momoshiki")[12].find("frame")
        events = [e.get("type") for e in cast]
        self.assertEqual(events.count("setTransform"), 1)
        self.assertEqual(events.count("setOugis"), 1)
        self.assertTrue(all(i < events.index("setTransform") for i, event in enumerate(events)
                            if event == "setAttackBox"))

    def test_shino_buff_uses_playable_swarm(self):
        unit = hero("Shino")
        self.assertEqual(unit[8].find("frame/e[@type='setBuff']").text, "17")
        self.assertEqual(unit[17].find("frame/e[@type='setMon']").text, "ShinoBugBone")
        bug_bone = ET.parse(RES / "Unit/Mon/ShinoBugBone.xml").getroot()
        self.assertEqual(bug_bone[0].find("data/p[@type='behaviour']").text, "AutoAI")
        self.assertGreaterEqual(int(bug_bone[0].find("data/p[@type='cd']").text), 300)
        swarm = bug_bone[7].find("frame")
        self.assertEqual(swarm.find("f").text, "Shino_BugBone_16")
        self.assertEqual(len(swarm.findall("e[@type='setAttackBox']")), 4)
        self.assertEqual(swarm[-1].get("type"), "setDetonation")

    def test_shino_skill_hitboxes_cover_visual_reach(self):
        unit = hero("Shino")
        s4 = unit.find("action[@name='skill04']/data")
        s5 = unit.find("action[@name='skill05']/data")
        self.assertEqual(int(s4.find("p[@type='attackRangeX']").text), 35)
        self.assertEqual(int(s4.find("p[@type='attackRangeY']").text), 56)
        self.assertEqual(int(s5.find("p[@type='attackRangeX']").text), 195)
        self.assertEqual(int(s5.find("p[@type='attackRangeY']").text), 60)
        for mon_name, min_rx in (("ShinoBugAir", 20), ("ShinoBugPillar", 25)):
            mon = ET.parse(RES / "Unit/Mon" / (mon_name + ".xml")).getroot()[7].find("data")
            self.assertEqual(mon.find("p[@type='attackType']").text, "aAttack")
            self.assertGreaterEqual(int(mon.find("p[@type='attackRangeX']").text), min_rx)
            self.assertEqual(int(mon.find("p[@type='attackRangeY']").text), 48)
        provider = (RES.parent / "Classes/Core/Mon/MonProvider.hpp").read_text(encoding="utf-8")
        self.assertIn('"ShinoBugAir"', provider)
        self.assertIn('"ShinoBugPillar"', provider)
        self.assertIn("DrawnReachMonster::create()", provider)

    def test_rasengan_uses_forward_collision(self):
        skill = hero("KonohamaruAdult")[8]
        self.assertEqual(skill.get("name"), "skill01")
        self.assertEqual(skill.find("data/p[@type='attackType']").text, "cAttack")
        self.assertEqual(len(skill.findall("frame/e[@type='setAttackBox']")), 8)
