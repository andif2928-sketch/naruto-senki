"""Runtime Lua checks for the five-page roster, intro overrides and empty diamonds."""
from pathlib import Path
import shutil
import subprocess
import unittest
import xml.etree.ElementTree as ET

PROJECT = Path(__file__).resolve().parents[2]


class SelectBatchTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("lua"), "Lua interpreter required")
    def test_select_grid_and_voices(self):
        subprocess.run(["lua", "-"], cwd=PROJECT, check=True, text=True, input="""
ns = {}
nswos = {u=function(v) return v * 2 end}
SelectLayer = {}
class = function() return {} end
dofile('lua/class/basic.lua')
dofile('lua/ui/SelectButton.lua')
dofile('lua/ui/NswosSelect.lua')
nswos.sprite = function(key, scale)
    return {key=key, scale=scale, setPosition=function(self,x,y) self.x,self.y=x,y end}
end
local standard = NswosSelect.previewSprite('Naruto', 1, 50, -20)
assert(standard.scale==1 and standard.x==50 and standard.y==-20)
local player = NswosSelect.previewSprite('Tayuya', 1, 50, -20)
local com = NswosSelect.previewSprite('Tayuya', 1, 50, -20, true)
assert(player.x>50 and player.x+com.x==100)
assert(NswosSelect.previewSprite('Iruka', 1, 0, 0).scale>1)
assert(NswosSelect.previewSprite('NarutoKCM', 1, 0, 0).scale<1)
assert(#ns.CharactersLayout == 120 and #ns.RosterPages == 5)
local seen = {}
for i, name in ipairs(ns.CharactersLayout) do
    assert(name ~= SelectButton.Char_None)
    if name ~= SelectButton.Char_None then
        assert(not seen[name])
        seen[name] = true
    end
    local c, r, page = NswosSelect.cardGrid(i, #ns.CharactersLayout)
    assert((page-1)*24 + r*8 + c+1 == i)
end
local skins = dofile('lua/class/HeroSkins.lua')
for base,skin in pairs({Pain='PainRoninSamurai', Tobirama='TobiramaRoninSamurai',
                        Nagato='NagatoKid', ObitoWar='TobiExtermination'}) do
    assert(seen[base] and not seen[skin])
    assert(skins.nextSkin(base,base)==skin and skins.nextSkin(base,skin)==base)
    assert(skins.baseOf(skin)==base)
end
local function exists(path)
    local f = io.open('Resources/'..path, 'rb')
    if not f then return false end
    assert(f:read(4) == 'OggS')
    f:close()
    return true
end
tools = {fileExists=exists}
save = {isVoice=function() return true end}
local played = {}
audio = {playSound=function(p) table.insert(played,p) end, unloadSound=function() end}
local layer = {performWithDelay=function(self,f) f() end}
for hero, voice in pairs({Kakashi='Kakashi', Hiruko='Hiruko', Code='Code', Eida='Eida', Pain='Pain', Suigetsu='Suigetsu', Hiruzen='HanJinchuriki', ObitoWar='ObitoUnmask',
                        Indra='Indra', Shibi='Shibi', Mangetsu='Mangetsu', Boruto='Boruto'}) do
    for i=1,12 do
        local n=#played
        SelectButton.playIntroVoice(layer,hero)
        assert(#played==n+1 and played[n+1]=='Audio/Intro/'..voice..'.ogg', hero)
    end
end
local count = #played
SelectButton.playIntroVoice(layer, 'Kurotsuchi')
assert(#played == count)
for _, hero in ipairs({'Hidan','Chiyo','MechaNaruto','Rasa','Raikage3','Jugo','Kinshiki','ObitoKid','KakashiKid'}) do
    for i=1,4 do
        math.random = function(n) assert(n==4) return i end
        SelectButton.playIntroVoice(layer, hero)
        assert(played[#played]=='Audio/Intro/'..hero..'/'..hero..i..'.ogg')
    end
end
""")

    def test_ninja_pixel_audio_and_summons(self):
        resources = PROJECT / "Resources"
        paths = {e.text.replace("\\", "/") for e in ET.parse(resources / "Audio/list.xml").iter("path")}
        for hero in ("Kinshiki", "ObitoKid", "KakashiKid"):
            unit = ET.parse(resources / f"Unit/Ninja/{hero}/{hero}.xml")
            clips = set()
            for i in range(1, 5):
                path = f"Audio/Intro/{hero}/{hero}{i}.ogg"
                self.assertIn(path, paths)
                clips.add((resources / path).read_bytes())
            self.assertEqual(len(clips), 4)
            for action in (["Dead", "Hurt"] if hero == "KakashiKid" else ["Dead"]):
                name = f"Audio/{hero}/{hero}_{action.lower()}.ogg"
                self.assertIn(name, paths)
                sounds = unit.findall(f"./action[@name='{action}']/frame/e[@type='setSound']")
                self.assertEqual([e.text for e in sounds].count(name), 1)
            if hero == "KakashiKid":
                summons = {e.text for e in unit.findall(".//e[@type='setMon']")}
                self.assertEqual(summons, {"KakashiKid_Raiju", "KakashiKid_Dogs2", "KakashiKid_Paku2"})
                for name in summons:
                    mon = ET.parse(resources / f"Unit/Mon/{name}.xml")
                    self.assertEqual(mon.findtext("./action[@name='Idle']/data/p[@type='behaviour']"), "Effect")
                    attack = mon.find("./action[@name='nAttack']")
                    self.assertIsNotNone(attack.find("frame/e[@type='setAttackBox']"))
                    self.assertIsNotNone(attack.find("frame/e[@type='setDetonation']"))

    def test_fugaku_backdrop_follows_caster(self):
        unit = PROJECT / "Resources/Unit"
        source = ET.parse(unit / "Projectile/FugakuFactorX.xml")
        self.assertIn("FugakuShoryu", [e.text for e in source.findall(".//e[@type='setMon']")])
        effect = ET.parse(unit / "Mon/FugakuShoryu.xml")
        self.assertEqual(effect.findtext(".//p[@type='behaviour']"), "ScreenBackdrop")
        self.assertIsNone(effect.find(".//e[@type='setAttackBox']"))
        self.assertIsNotNone(effect.find(".//e[@type='setDetonation']"))

    def test_kurama_voice_only_at_start(self):
        xml = ET.parse(PROJECT / "Resources/Unit/Ninja/NarutoKuramaLink/NarutoKuramaLink.xml")
        skill = xml.find("./action[@name='skill05']/frame")
        sounds = [e.text for e in skill.findall("e[@type='setSound']")]
        voice = "Audio/NarutoKuramaLink/KURAMA.ogg"
        self.assertEqual(sounds[0], voice)
        self.assertEqual(sounds.count(voice), 1)
        impl = (PROJECT / "Classes/Core/Shinobi/NarutoKuramaLink.hpp").read_text()
        self.assertNotIn(voice, impl)

    def test_no_extra_hold_before_transform(self):
        for hero in ("NarutoHokage", "MinatoHokage", "FinalNaruto", "Danzo", "ObitoRikudou"):
            xml = ET.parse(PROJECT / f"Resources/Unit/Ninja/{hero}/{hero}.xml")
            frame = next(
                f for f in xml.findall("./action/frame") if f.find("e[@type='setTransform']") is not None)
            events = list(frame)
            index = events.index(frame.find("e[@type='setTransform']"))
            tail = [e for e in events[:index] if e.tag == "f" or e.get("type") == "setDelay"]
            self.assertFalse(any(e.tag == "e" and float(e.text) > 0 for e in tail[-2:]), hero)
            poses = [e.text for e in tail if e.tag == "f"]
            self.assertNotEqual(poses[-1], poses[-2], hero)
