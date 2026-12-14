"""Keep hit windows aligned with the imported frames, including flipped S2."""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

PROJECT = Path(__file__).resolve().parents[2]


def timeline(hero, action):
    root = ET.parse(PROJECT / f"Resources/Unit/Ninja/{hero}/{hero}.xml")
    return root.find(f"action[@name='{action}']/frame")


def contacts(hero, action):
    number = 0
    for node in timeline(hero, action):
        if node.tag == "f":
            number += 1
            name = node.text
        elif node.get("type") == "setAttackBox":
            yield number, name


class ContactTimingTest(unittest.TestCase):
    def test_hiruko_guard_brackets_active_skills(self):
        for slot in range(1, 6):
            frames = timeline("Hiruko", f"skill0{slot}")
            guards = [(i, e.text) for i, e in enumerate(frames)
                      if e.get("type") == "setCommand" and e.text in ("setInvincible", "reInvincible")]
            self.assertEqual(guards, [] if slot == 2 else
                             [(0, "setInvincible"), (len(frames) - 1, "reInvincible")])

    def test_hiruko_reach_covers_each_contact(self):
        header = (PROJECT / "Classes/Core/Shinobi/Hiruko.hpp").read_text()
        names = re.findall(r'"(Hiruko_NAttack_\d+)"', header)
        self.assertEqual(names, [name for _, name in contacts("Hiruko", "nAttack")])
        self.assertEqual(len(names), 12)

    def test_hebi_impact_frames(self):
        hits = [n for n, _ in contacts("SasukeHebi", "nAttack")]
        self.assertEqual(hits, [2, 9, 17, 29, 35, 42])
        self.assertEqual(len(list(contacts("SasukeHebi", "skill02"))), 16)
        moves = [int(e.text) for e in timeline("SasukeHebi", "skill02") if e.get("type") == "setMove"]
        self.assertEqual(moves, [-24])

    def test_hiruko_wave_pulls_through_contact_before_launch(self):
        frames = timeline("Hiruko", "skill02")
        hits = [(n, name) for n, name in contacts("Hiruko", "skill02")]
        effects = [e.text for e in frames if e.get("type") == "setAttackBox"]
        self.assertEqual([n for n, _ in hits], [2, 3, 4, 5, 8, 9, 10, 11])
        self.assertEqual(effects, ["a_hit"] + ["s_hit"] * 5 + ["f_hit"] * 2)
        header = (PROJECT / "Classes/Core/Shinobi/Hiruko.hpp").read_text()
        wave = re.findall(r'\{"(Hiruko_Skill02_\d+)", (\d+)\}', header)
        self.assertEqual([name for name, _ in wave], [name for _, name in hits])
        for _, reach in wave:
            self.assertGreaterEqual(int(reach), 360)
            self.assertLessEqual(int(reach), 440)

    def test_hiruko_s1_lightning_sequence(self):
        def summons(slot):
            return [e.text for e in timeline("Hiruko", slot) if e.get("type") == "setMon"]

        self.assertEqual(summons("skill01"), ["HirukoLightningClone", "HirukoPetirViral"])
        self.assertEqual(summons("skill04"), ["HirukoPetirViral"])
        for mon, hits in zip(summons("skill01"), (6, 4)):
            root = ET.parse(PROJECT / f"Resources/Unit/Mon/{mon}.xml")
            events = root.findall("action[@name='nAttack']/frame/e[@type='setAttackBox']")
            self.assertEqual([e.text for e in events], ["a_hit"] * hits)

    def test_hiruko_s1_returns_on_caster_ground_line(self):
        import plistlib
        from PIL import Image

        action = timeline("Hiruko", "skill01")
        recovery = [f"Hiruko_Skill01_{i}" for i in range(15, 19)]
        frames = [f.text for f in action.findall("f")]
        self.assertEqual(len(frames), 18)
        self.assertEqual(frames[-4:], recovery)
        clone = ET.parse(PROJECT / "Resources/Unit/Mon/HirukoLightningClone.xml")
        self.assertFalse(set(recovery).intersection(f.text for f in clone.iter("f")))
        # Measure opaque shoe pixels near the caster axis, ignoring blue lightning.
        remaining = set(recovery + [f"Hiruko_Idle_{i:02d}" for i in range(1, 6)])
        for atlas in (PROJECT / "Resources/Unit/Ninja/Hiruko").glob("*.plist"):
            data = plistlib.loads(atlas.read_bytes())["frames"]
            for name in remaining.intersection(data):
                frame = data[name]
                x, y, w, h = map(int, re.findall(r"\d+", frame["frame"]))
                ox, oy = map(float, re.findall(r"-?[\d.]+", frame["offset"]))
                height = int(re.findall(r"\d+", frame["sourceSize"])[1])
                with Image.open(atlas.with_suffix(".png")) as sheet:
                    if frame["rotated"]:
                        sprite = sheet.crop((x, y, x + h, y + w)).rotate(90, expand=True)
                    else:
                        sprite = sheet.crop((x, y, x + w, y + h))
                pixels = sprite.convert("RGBA").load()
                feet = [height / 2 + oy + h / 2 - 1 - j
                        for i in range(w) if abs(i + ox - w / 2) < 32
                        for j in range(h) if pixels[i, j][3] > 220
                        and abs(pixels[i, j][0] - pixels[i, j][2]) < 52]
                self.assertEqual(min(feet), 0, name)
                remaining.remove(name)
        self.assertFalse(remaining)
