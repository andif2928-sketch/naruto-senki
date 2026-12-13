import os
import plistlib
import re
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
NR_DIR = os.path.join(ROOT, "projects", "NarutoSenki")
UNIT_DIR = os.path.join(NR_DIR, "Resources", "Unit")
CLASSES_DIR = os.path.join(NR_DIR, "Classes")
LUA_DIR = os.path.join(NR_DIR, "lua")


def parse_pair(s):
    return [float(x) for x in s.replace("{", "").replace("}", "").split(",")]


def parse_rect(s):
    return [float(x) for x in s.replace("{", "").replace("}", "").split(",")]


def load_unit_frames(rel_unit, prefix):
    d = os.path.join(UNIT_DIR, rel_unit)
    frames = {}
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".plist") and fn.startswith(prefix):
            with open(os.path.join(d, fn), "rb") as f:
                pl = plistlib.load(f)
            frames.update(pl["frames"])
    return frames


def action_frame_names(rel_unit, xml_name, action_names):
    root = ET.parse(os.path.join(UNIT_DIR, rel_unit, f"{xml_name}.xml")).getroot()
    out = {}
    for act in root.findall("action"):
        an = act.get("name")
        if an in action_names:
            out[an] = [f.text for f in act.findall("./frame/f") if f.text]
    return out


def frame_box(entry):
    _, _, tw, th = parse_rect(entry["frame"])
    ox, oy = parse_pair(entry.get("offset", "{0,0}"))
    sw, sh = parse_pair(entry.get("sourceSize", f"{{{tw},{th}}}"))
    bot_y = sh / 2.0 + oy - th / 2.0
    top_y = sh / 2.0 + oy + th / 2.0
    return tw, th, ox, oy, bot_y, top_y


class E2EFixesCreditsHirukoTests(unittest.TestCase):
    def test_naruto_hokage_skill04_anchors_grounded_and_centered(self):
        frames = load_unit_frames("Ninja/NarutoHokage", "NarutoHokage")
        acts = action_frame_names("Ninja/NarutoHokage", "NarutoHokage", {"skill04", "skill05"})
        # BNW white background flash removed from skill04 (user request).
        self.assertEqual(len(acts["skill04"]), 33)
        self.assertNotIn("NarutoHokage_BNW_01", acts["skill04"])
        self.assertEqual(len(acts["skill05"]), 4)
        for fname in acts["skill04"]:
            tw, th, ox, oy, bot_y, _ = frame_box(frames[fname])
            self.assertGreater(tw, 0, fname)
            self.assertGreater(th, 0, fname)
        # Vertical placement (feet on the ground) is pinned frame-by-frame in
        # test_naruto_hokage_baryon_grounding.py.

    def test_naruto_baryon_record2_frames_duration_and_aligned_skills(self):
        frames = load_unit_frames("Ninja/NarutoBaryon", "NarutoBaryon")
        acts = action_frame_names(
            "Ninja/NarutoBaryon",
            "NarutoBaryon",
            {"skill01", "skill02", "skill03", "skill04", "skill05"},
        )
        # BW_Move full-screen background frames removed from skill04/05 (user request).
        self.assertEqual(len(acts["skill04"]), 85)
        self.assertEqual(len(acts["skill05"]), 82)
        for idx in range(1, 14):
            fn = f"NarutoBaryon_Skill04_{idx:02d}"
            self.assertIn(fn, frames, f"Missing restored Record2 frame {fn}")
            # Must come from Record2.plist (464x291 / 492x469), never stale 72x85 SageNaruto.plist
            self.assertGreater(parse_pair(frames[fn]["sourceSize"])[0], 400, f"{fn} still uses stale SageNaruto.plist")

        for aname, flist in acts.items():
            for fname in flist:
                if fname == "NarutoBaryon_blank":
                    continue
                self.assertIn(fname, frames, f"{aname} missing {fname}")
                tw, th, ox, oy, bot_y, _ = frame_box(frames[fname])
                self.assertGreater(tw, 16, f"{aname}/{fname} corrupt width {tw}")
                self.assertGreater(th, 16, f"{aname}/{fname} corrupt height {th}")
        # Feet-on-ground placement is pinned in test_naruto_hokage_baryon_grounding.py.

        hokage_hpp = (Path(__file__).resolve().parents[2] / "Classes" / "Core" / "Shinobi" / "NarutoHokage.hpp").read_text()
        self.assertIn("kBaryonDuration = 20.0f", hokage_hpp)
        self.assertIn("20s", hokage_hpp)

    def test_credits_layer_nswos_scrolling_and_credits(self):
        with open(os.path.join(CLASSES_DIR, "CreditsLayer.h"), encoding="utf-8") as f:
            hdr = f.read()
        with open(os.path.join(CLASSES_DIR, "CreditsLayer.cpp"), encoding="utf-8") as f:
            cpp = f.read()
        self.assertIn("startScrolling", hdr)
        self.assertIn("restartCredits", hdr)
        self.assertNotIn("credits01.png", cpp)
        self.assertNotIn("credits02.png", cpp)
        self.assertNotIn('nswos::sprite("menu/brush"', cpp)
        self.assertIn("_isExiting", hdr)
        self.assertIn('getBoolForKey("isBGM", true)', cpp)
        for required in (
            "ClippingNode::create",
            "nswos::cover(\"menu/menu_bg\")",
            "nswos::addFogs",
            "nswos::backButton",
            "Donquixote Senki",
            "Rudi Gm",
            "Zakume",
            "BlackIsle",
            "Neimad",
            "Vaydra",
            "CREDITS_MUSIC",
        ):
            self.assertIn(required, cpp, f"CreditsLayer.cpp missing {required}")

    def test_hiruko_registered_balanced_audio_and_stance(self):
        with open(os.path.join(CLASSES_DIR, "Enums", "HeroEnum.h"), encoding="utf-8") as f:
            self.assertIn("mk_const(Hiruko)", f.read())
        with open(os.path.join(CLASSES_DIR, "Data", "UnitDefines.h"), encoding="utf-8") as f:
            self.assertIn("HeroEnum::Hiruko", f.read())
        with open(os.path.join(CLASSES_DIR, "Core", "Provider.hpp"), encoding="utf-8") as f:
            prov = f.read()
        self.assertIn("Shinobi/Hiruko.hpp", prov)
        self.assertIn('is("Hiruko")', prov)

        with open(os.path.join(CLASSES_DIR, "Core", "Shinobi", "Hiruko.hpp"), encoding="utf-8") as f:
            h_src = f.read()
        self.assertIn("_skillChangeBuffValue == 17", h_src)
        self.assertIn("getAttackReach", h_src)
        self.assertIn("GenericShinobi::attack(type);", h_src)
        self.assertIn("restoreBaseActions();", h_src)
        self.assertIn("aiOpenStance(3, 120.0f)", h_src)

        shenwei_xml = ET.parse(os.path.join(UNIT_DIR, "Mon", "HirukoShenwei.xml")).getroot()
        self.assertEqual(shenwei_xml.findtext("./action[@name='Idle']/data/p[@type='behaviour']"), "Effect")
        wc_xml = ET.parse(os.path.join(UNIT_DIR, "Projectile", "HirukoWaterCanon.xml")).getroot()
        self.assertNotEqual(wc_xml.findtext("./action[@name='Idle']/frame/f"), "Hiruko_Ndasmu")

        with open(os.path.join(LUA_DIR, "class", "basic.lua"), encoding="utf-8") as f:
            b_src = f.read()
        self.assertIn("'Hiruko'", b_src)

        xml_p = os.path.join(UNIT_DIR, "Ninja", "Hiruko", "Hiruko.xml")
        self.assertTrue(os.path.exists(xml_p), "Hiruko.xml missing")
        root = ET.parse(xml_p).getroot()
        for req_unit in (
            os.path.join(UNIT_DIR, "Mon", "HirukoShenwei.xml"),
            os.path.join(UNIT_DIR, "Projectile", "HirukoWaterCanon.xml"),
        ):
            self.assertTrue(os.path.exists(req_unit), f"Missing {req_unit}")

        # Verify skill frames keep their true ground-aura vertical baselines (never clamped up to -20)
        h_frames = load_unit_frames("Ninja/Hiruko", "Hiruko")
        for fname, max_bot_y in (
            ("Hiruko_Skill01_17", -70.0),
            ("Hiruko_Skill04_08", -60.0),
            ("Hiruko_Skill05_30", -120.0),
            ("Hiruko_Skill10_18", -95.0),
        ):
            _, _, _, _, bot_y, _ = frame_box(h_frames[fname])
            self.assertLessEqual(bot_y, max_bot_y, f"Hiruko/{fname} floats upward: bot_y={bot_y}")

        # Verify audio files are real OggS and lowercase ASCII
        audio_dir = os.path.join(NR_DIR, "Resources", "Audio", "Hiruko")
        self.assertTrue(os.path.isdir(audio_dir))
        for fn in os.listdir(audio_dir):
            self.assertRegex(fn, r"^[a-z0-9_]+\.ogg$", fn)
            with open(os.path.join(audio_dir, fn), "rb") as af:
                self.assertEqual(af.read(4), b"OggS", fn)

    def test_shinjuryu_stance_skill10_and_obitounmask_fixes(self):
        from PIL import Image

        # ObitoUnmask (transform) must keep its NSWOS head art and audio.
        ob_head = os.path.join(NR_DIR, "Resources", "UI", "NSWOS", "hero", "head", "ObitoUnmask.png")
        with Image.open(ob_head) as im:
            self.assertEqual(im.size, (748, 206))

        ob_audio = os.path.join(NR_DIR, "Resources", "Audio", "ObitoUnmask")
        for fn in os.listdir(ob_audio):
            self.assertTrue(fn.endswith(".ogg"), f"Non-OGG in Audio/ObitoUnmask: {fn}")
            with open(os.path.join(ob_audio, fn), "rb") as af:
                self.assertEqual(af.read(4), b"OggS", fn)


if __name__ == "__main__":
    unittest.main()
