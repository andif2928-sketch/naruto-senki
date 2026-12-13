"""Regression tests for MechaNaruto and the independent Tobirama Ronin skin."""

from __future__ import annotations

import plistlib
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image

REPO = Path(__file__).resolve().parents[2]


class RosterTobiramaSwapTests(unittest.TestCase):
    def test_mecha_naruto_is_a_standalone_hero(self) -> None:
        self.assertIn("HeroEnum::MechaNaruto,", (REPO / "Classes/Data/UnitDefines.h").read_text())
        self.assertNotIn("MechaNaruto", (REPO / "lua/class/HeroSkins.lua").read_text())
        unit = ET.parse(REPO / "Resources/Unit/Ninja/MechaNaruto/MechaNaruto.xml")
        self.assertEqual(len(unit.findall("action")), 13)
        self.assertEqual(len(unit.findall("./action[@name='skill05']//e[@type='setOugis']")), 1)
        self.assertIsNone(unit.find(".//e[@type='setTransform']"))

    def test_alternate_kits_are_skins_only(self) -> None:
        basic_lua = (REPO / "lua" / "class" / "basic.lua").read_text(encoding="utf-8")
        m = re.search(r"ns\.CharactersLayout\s*=\s*\{(.*?)\n\}", basic_lua, re.S)
        self.assertIsNotNone(m)
        slots = re.findall(r"'([^']+)'", m.group(1))
        self.assertEqual(len(slots), 120)
        self.assertEqual(len(set(slots)), 120)
        self.assertIn("Boruto", slots)
        self.assertIn("Genma", slots)
        self.assertNotIn("PainChikusudo", slots)
        skins = (REPO / "lua/class/HeroSkins.lua").read_text()
        pool = (REPO / "Classes/Data/UnitDefines.h").read_text()
        registry = (REPO / "Classes/Data/CharacterRegistry.h").read_text()
        for skin, base in {
            "PainRoninSamurai": "Pain", "TobiramaRoninSamurai": "Tobirama",
            "NagatoKid": "Nagato", "TobiExtermination": "ObitoWar",
        }.items():
            self.assertIn(base, slots)
            self.assertNotIn(skin, slots)
            self.assertNotIn("HeroEnum::" + skin + ",", pool)
            self.assertIn(f"id = '{skin}'", skins.split(f"    {base} = {{")[1].split("\n    },")[0])
            self.assertIn(f'{{"{skin}", false}}', registry)
            self.assertRegex(registry, rf"name == HeroEnum::{skin}\)\s+return HeroEnum::{base};")
        self.assertIn("Delta", slots[96:])

    def test_tobirama_ronin_assets_ascii_audio_and_nswos_ui(self) -> None:
        unit_dir = REPO / "Resources" / "Unit" / "Ninja" / "TobiramaRoninSamurai"
        self.assertTrue((unit_dir / "TobiramaRoninSamurai.xml").is_file())
        for pl in unit_dir.glob("*.plist"):
            with pl.open("rb") as fh:
                frames = plistlib.load(fh)["frames"]
            for k in frames:
                self.assertTrue(k.isascii() and " " not in k, f"Bad frame key {k} in {pl.name}")
        ui_reqs = {
            REPO / "Resources" / "UI" / "NSWOS" / "hero" / "sel" / "TobiramaRoninSamurai.png": (176, 176),
            REPO / "Resources" / "UI" / "NSWOS" / "hero" / "half" / "TobiramaRoninSamurai.png": (1226, 886),
            REPO / "Resources" / "UI" / "NSWOS" / "hero" / "head" / "TobiramaRoninSamurai.png": (748, 206),
            REPO / "Resources" / "UI" / "NSWOS" / "hero" / "slain" / "TobiramaRoninSamurai.png": (144, 144),
            REPO / "Resources" / "UI" / "NSWOS" / "result" / "small" / "TobiramaRoninSamurai.png": (72, 72),
            REPO / "Resources" / "OugisNSWOS" / "TobiramaRoninSamurai_CutIn.png": (934, 720),
        }
        for s in range(1, 6):
            ui_reqs[REPO / "Resources" / "UI" / f"TobiramaRoninSamurai_skill{s}.png"] = (176, 176)
        for path, dims in ui_reqs.items():
            self.assertTrue(path.is_file(), f"Missing UI asset {path}")
            with Image.open(path) as im:
                self.assertEqual(im.size, dims, f"Unexpected size for {path.name}")


if __name__ == "__main__":
    unittest.main()
