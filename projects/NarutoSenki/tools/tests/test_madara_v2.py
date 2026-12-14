"""MadaraV2 should never wait for an omitted cinematic or hit through a second actor."""
from pathlib import Path
import plistlib
import unittest
import xml.etree.ElementTree as ET


RES = Path(__file__).resolve().parents[2] / "Resources"
KIT = RES / "Unit/Ninja/MadaraEMS"


class MadaraV2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hero = ET.parse(KIT / "MadaraEMS.xml").getroot()
        cls.armor = ET.parse(RES / "Unit/Mon/MadaraEMSArmor.xml").getroot()

    def test_only_visible_frames_with_stable_body_canvas(self):
        sheets = KIT.glob("*.plist")
        frames = {k: v for p in sheets for k, v in plistlib.loads(p.read_bytes())["frames"].items()}
        self.assertEqual(set(frames), {f.text for root in (self.hero, self.armor) for f in root.iter("f")})
        for name, frame in frames.items():
            self.assertNotRegex(name, "Meteor|Skill05|Bg_|AfterUlti|Empty|Pain|Nagato")
            self.assertEqual(frame["sourceSize"], "{84,104}", name)
        self.assertEqual(frames["MadaraEMS_Idle_01"]["offset"], "{-13.5,-10}")
        self.assertEqual(frames["MadaraEMS_Armor_00"]["offset"], "{-29.5,127.5}")

    def test_no_cinematic_hold(self):
        for action in self.hero[7:13]:
            for delay in action.findall(".//e[@type='setDelay']"):
                self.assertLessEqual(float(delay.text), 0)
            self.assertFalse(action.findall(".//e[@type='setBullet']"))
        meteor = [f.text for f in self.hero[11].iter("f")]
        self.assertEqual(meteor[-25:], [f"MadaraEMS_Skill04_{i:02d}" for i in range(25)])

    def test_susanoo_finishes_with_the_caster(self):
        cast = list(self.hero[12].find("frame"))
        starts = [i for i, e in enumerate(cast) if e.get("type") == "setMon"]
        self.assertEqual(len(starts), 1)
        self.assertEqual(cast[starts[0]].text, "MadaraEMSArmor")
        self.assertEqual([e.text for e in cast if e.get("type") == "setOugis"], ["10"])
        self.assertEqual([e.get("type") for e in cast[-2:]], ["setTransform", "setCommand"])
        self.assertEqual(cast[-1].text, "reInvincible")
        overlay = list(self.armor[7].find("frame"))
        self.assertEqual(overlay[-1].get("type"), "setDetonation")
        self.assertEqual([f.text for f in overlay if f.tag == "f"],
                         [f"MadaraEMS_Armor_{i:02d}" for i in range(52)])
        self.assertFalse(self.armor.findall(".//e[@type='setAttackBox']"))
        for seq in (cast[starts[0]+1:], overlay):
            self.assertEqual([e.text for e in seq if e.get("type") == "setDelay"], ["-2"] * 52)
            self.assertEqual(sum(e.tag == "f" for e in seq), 52)

    def test_attack_timing_and_visual_sweep(self):
        for action, expected in zip(self.hero[7:13], (-1, -4, -4, -4, -1, -2)):
            delays = action.findall(".//e[@type='setDelay']")
            self.assertTrue(delays)
            self.assertEqual({int(e.text) for e in delays}, {expected})
        frames = list(self.armor[7].find("frame"))
        self.assertEqual([(e.text, frames[i+1].text) for i, e in enumerate(frames)
                          if e.get("type") == "setSkillEffect"],
                         [("expandArmorSlash", "MadaraEMS_Armor_24"),
                          ("resetArmorSlash", "MadaraEMS_Armor_46")])

    def test_voice_ownership(self):
        sounds = {e.text for e in self.hero.findall(".//e[@type='setSound']")}
        self.assertTrue(all(s.startswith("Audio/MadaraEMS/") for s in sounds))
        self.assertEqual(sounds, {p.relative_to(RES).as_posix() for p in (RES / "Audio/MadaraEMS").glob("*.ogg")})
        preload = set((RES / "Audio/preload/MadaraEMS.txt").read_text().splitlines())
        self.assertTrue((sounds | {"Audio/Ougis/MadaraEMS_ougis.ogg", "Audio/Intro/MadaraEMS.ogg"}) <= preload)
