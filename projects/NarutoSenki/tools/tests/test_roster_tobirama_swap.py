"""Regression tests for replacing MechaNaruto with TobiramaRoninSamurai as a skin."""

from __future__ import annotations

import os
import plistlib
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image

REPO = Path(__file__).resolve().parents[2]


class RosterTobiramaSwapTests(unittest.TestCase):
    def test_mecha_naruto_completely_removed(self) -> None:
        hits: list[str] = []
        for sub in ("Classes", "lua", "tools"):
            for p in (REPO / sub).rglob("*"):
                if not p.is_file() or "__pycache__" in p.parts or p.name == "test_roster_tobirama_swap.py":
                    continue
                if "MechaNaruto" in p.name or (p.suffix in {".h", ".hpp", ".cpp", ".lua", ".py", ".json", ".toml", ".xml"} and "MechaNaruto" in p.read_text(errors="ignore")):
                    hits.append(str(p.relative_to(REPO)))
        for p in (REPO / "Resources").rglob("*"):
            if "MechaNaruto" in str(p):
                hits.append(str(p.relative_to(REPO)))
        list_xml = (REPO / "Resources" / "Audio" / "list.xml").read_text(errors="ignore")
        if "MechaNaruto" in list_xml:
            hits.append("Resources/Audio/list.xml")
        self.assertEqual(hits, [], f"MechaNaruto references remain: {hits}")

    def test_alternate_kits_are_skins_only(self) -> None:
        basic_lua = (REPO / "lua" / "class" / "basic.lua").read_text(encoding="utf-8")
        m = re.search(r"ns\.CharactersLayout\s*=\s*\{(.*?)\n\}", basic_lua, re.S)
        self.assertIsNotNone(m)
        slots = re.findall(r"'([^']+)'", m.group(1))
        self.assertEqual(len(slots), 118)
        self.assertEqual(len(set(slots)), 118)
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
