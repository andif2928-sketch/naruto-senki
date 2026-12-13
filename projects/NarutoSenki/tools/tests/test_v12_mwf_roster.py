"""Regression tests for V12 & MWF roster additions, replacements, audio, reach, and UI."""

from __future__ import annotations

import json
import os
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CLASSES_ROOT = REPO_ROOT / "Classes"
RES_ROOT = REPO_ROOT / "Resources"
UNIT_ROOT = RES_ROOT / "Unit"
AUDIO_ROOT = RES_ROOT / "Audio"
LUA_ROOT = REPO_ROOT / "lua"
TOOLS_ROOT = REPO_ROOT / "tools"


def _exact_case_exists(root: Path, rel_path: str) -> bool:
    """Verify every path component exists with exact filesystem case."""
    cur = root
    for part in Path(rel_path).parts:
        if not cur.is_dir():
            return False
        if part not in os.listdir(cur):
            return False
        cur = cur / part
    return cur.is_file()


class V12MwfRosterTests(unittest.TestCase):
    def test_v12_mwf_all_audio_ascii_ogg_and_cased(self) -> None:
        xml_paths = [
            UNIT_ROOT / "Ninja" / "Raikage3" / "Raikage3.xml",
            UNIT_ROOT / "Ninja" / "Toneri" / "Toneri.xml",
        ]
        xml_paths.extend(sorted((UNIT_ROOT / "Projectile").glob("Toneri*.xml")))

        for xml_path in xml_paths:
            self.assertTrue(xml_path.is_file(), f"Missing XML: {xml_path}")
            root = ET.parse(xml_path).getroot()
            for ev in root.findall(".//e[@type='setSound']"):
                val = (ev.text or "").strip()
                self.assertRegex(
                    val,
                    r"^Audio/[A-Za-z0-9_]+/[a-z0-9_]+\.ogg$",
                    f"Non-normalized setSound {val!r} in {xml_path.name}",
                )
                rel_after_audio = val.removeprefix("Audio/")
                self.assertTrue(
                    _exact_case_exists(AUDIO_ROOT, rel_after_audio),
                    f"Missing or mismatched-case audio {val} referenced in {xml_path.name}",
                )

        for rel in (
            AUDIO_ROOT / "Intro" / "Raikage3.ogg",
            AUDIO_ROOT / "Intro" / "Toneri.ogg",
            AUDIO_ROOT / "Ougis" / "Raikage3_ougis.ogg",
            AUDIO_ROOT / "Ougis" / "Toneri_ougis.ogg",
        ):
            self.assertTrue(rel.is_file(), f"Missing Intro/Ougis audio: {rel}")
            self.assertEqual(rel.read_bytes()[:4], b"OggS", f"{rel} is not valid Ogg Vorbis (header={rel.read_bytes()[:4]!r})")

        for unit in ("Raikage3", "Toneri"):
            udir = AUDIO_ROOT / unit
            self.assertTrue(udir.is_dir(), f"Missing Audio dir: {udir}")
            for af in sorted(udir.iterdir()):
                if af.is_file():
                    self.assertEqual(af.suffix, ".ogg", f"Non-ogg file in Audio/{unit}: {af.name}")
                    self.assertEqual(af.read_bytes()[:4], b"OggS", f"Fake ogg (not OggS) in Audio/{unit}: {af.name}")
        for orphan in ("Lbscs.ogg", "Lsduar.ogg", "Lstrkcs.ogg", "Traikage_skill5.ogg"):
            self.assertFalse((AUDIO_ROOT / "Raikage3" / orphan).exists(), f"Orphan Raikage3 clip left: {orphan}")

        audio_list = ET.parse(AUDIO_ROOT / "list.xml").getroot()
        srcs = {node.attrib.get("src") for node in audio_list.findall(".//path")}
        for unit in ("Raikage3", "Toneri"):
            self.assertIn(unit, srcs, f"{unit} missing from Audio/list.xml")
        for node in audio_list.findall(".//path"):
            src = node.attrib.get("src")
            if src in ("Raikage3", "Toneri"):
                rel_p = (node.text or "").strip().replace("\\", "/")
                self.assertTrue(rel_p.endswith(".ogg"), f"list.xml non-ogg entry under {src}: {rel_p}")
                self.assertTrue(_exact_case_exists(AUDIO_ROOT, rel_p.removeprefix("Audio/")), f"Dead list.xml entry {rel_p}")

    def test_v12_mwf_no_orphan_actions_or_subunits(self) -> None:
        self.assertFalse((UNIT_ROOT / "Projectile" / "Danzo.xml").exists())
        raikage = ET.parse(UNIT_ROOT / "Ninja" / "Raikage3" / "Raikage3.xml").getroot()
        bullets = {ev.text.strip() for ev in raikage.findall(".//e[@type='setBullet']") if ev.text}
        self.assertNotIn("Danzo", bullets)
        self.assertEqual([a.attrib.get("name") for a in raikage.findall("./action") if a.attrib.get("name") == "KnockDownDown"], [])

    def test_v12_mwf_drawn_reach_caps(self) -> None:
        for hero in ("Raikage3", "Toneri"):
            hpp = CLASSES_ROOT / "Core" / "Shinobi" / f"{hero}.hpp"
            self.assertTrue(hpp.is_file(), f"Missing header: {hpp}")
            text = hpp.read_text(encoding="utf-8")
            self.assertIn("getAttackReach(bool front) override", text)
            self.assertIn("getDrawnAttackReach(front)", text)

            xml_path = UNIT_ROOT / "Ninja" / hero / f"{hero}.xml"
            self.assertTrue(xml_path.is_file(), f"Missing XML: {xml_path}")
            root = ET.parse(xml_path).getroot()
            for slot in ("nAttack", "skill01", "skill02", "skill03", "skill04", "skill05"):
                rx_node = root.find(f"./action[@name='{slot}']/data/p[@type='attackRangeX']")
                if rx_node is not None and rx_node.text:
                    self.assertLessEqual(int(rx_node.text), 112, f"{hero} {slot} attackRangeX too large: {rx_node.text}")

    def test_toneri_stance_single_tap_nattack(self) -> None:
        hpp = (CLASSES_ROOT / "Core" / "Shinobi" / "Toneri.hpp").read_text(encoding="utf-8")
        self.assertIn("canCancelNAttackOnRelease() const override", hpp)
        self.assertIn("!isStanceActive()", hpp)
        xml_root = ET.parse(UNIT_ROOT / "Ninja" / "Toneri" / "Toneri.xml").getroot()
        s3 = xml_root.find("./action[@name='skill03']")
        self.assertEqual(s3.find("./data/p[@type='attackType']").text.strip(), "cBuff")
        s12 = xml_root.find("./action[@name='skill12']")
        evs = [(e.get("type"), (e.text or "").strip()) for e in s12.findall("./frame/e")]
        self.assertIn(("setCommand", "findTarget"), evs)
        self.assertIn(("setCommand", "setTransport"), evs)
        self.assertTrue(any(t == "setActionResume" for t, _ in evs))

    def test_roster_layout_opsi_b_and_suigetsu_diamond(self) -> None:
        basic_lua = (LUA_ROOT / "class" / "basic.lua").read_text(encoding="utf-8")
        tokens = re.findall(
            r"'([^']+)'|\b(_None)\b",
            basic_lua.split("ns.CharactersLayout = {")[1].split("}")[0],
        )
        slots = [a or b for a, b in tokens]
        self.assertEqual(len(slots), 120)
        self.assertEqual(slots[115:117], ["Code", "Eida"])
        self.assertNotIn("_None", slots)
        self.assertEqual(len(set(slots)), 120)
        self.assertEqual(slots[48:56], "Gaara YugitoEdo Yagura RoshiEdo HanJinchuriki Utakata Fuu KillerBee".split())
        for hero in "MetalLee SumireKakei Deepa HimawariTBV UzumakiAshina".split():
            self.assertNotIn(hero, slots)
            self.assertFalse((UNIT_ROOT / "Ninja" / hero).exists())

        diamonds = json.loads((TOOLS_ROOT / "select_diamond_faces.json").read_text(encoding="utf-8"))
        self.assertEqual(diamonds["Suigetsu"][3], "branding")

    def test_v12_mwf_no_phantom_projectile_damage(self) -> None:
        for proj in ("ToneriBullet2T", "ToneriWos3"):
            root = ET.parse(UNIT_ROOT / "Projectile" / f"{proj}.xml").getroot()
            na = root.find("./action[@name='nAttack']")
            boxes = na.findall(".//e[@type='setAttackBox']")
            av = int((na.find("./data/p[@type='attackValue']").text or "0").strip())
            if not boxes:
                self.assertEqual(av, 0, f"{proj}.xml has attackValue={av} with 0 setAttackBox")


if __name__ == "__main__":
    unittest.main()
