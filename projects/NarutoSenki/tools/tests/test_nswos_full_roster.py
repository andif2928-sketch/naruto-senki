"""Character Select, damage poses and the shared offline/online stage picker."""
from pathlib import Path
import plistlib
import shutil
import subprocess
import unittest
import xml.etree.ElementTree as ET

PROJECT = Path(__file__).resolve().parents[2]
NINJA = PROJECT / "Resources/Unit/Ninja"


def action(hero, name):
    return ET.parse(NINJA / hero / (hero + ".xml")).find(f"./action[@name='{name}']/frame")


class FullRosterTests(unittest.TestCase):
    def test_damage_and_hover_frames(self):
        for state in ("Float", "AirHurt", "KnockDown", "Dead"):
            frames = action("Code", state).findall("f")
            self.assertTrue(frames)
            for f in frames:
                self.assertTrue(f.text.startswith(("Code_Hurt_", "Code_KnockDown_")))
        atlas = plistlib.loads((NINJA / "Pakura/Pakura_3.plist").read_bytes())["frames"]
        idle = [atlas[f.text] for f in action("Pakura", "Idle").findall("f")]
        self.assertTrue(idle)
        self.assertEqual(len({f["frame"] for f in idle}), 1)
        self.assertNotEqual(idle[0]["frame"], atlas["Pakura_Skill02_16"]["frame"])
        self.assertTrue(all(f.text.startswith("Pakura_Hover_") for f in action("Pakura", "Idle").findall("f")))
        self.assertGreater(len({f["offset"] for f in idle}), 3)
        self.assertTrue(any(f.text.startswith("Pakura_Idle_") for f in action("Pakura", "skill10").findall("f")))

    def test_boruto_dash_before_explosion_and_transform(self):
        ult = action("Boruto", "skill05")
        frames = [e.text for e in ult.findall("f")]
        self.assertEqual(frames[1:7], [f"Boruto_Skill05_{n:02}" for n in range(2, 8)])
        self.assertEqual(frames[-8:], ["Boruto_Skill05_23"] + [f"Boruto_Skill05_{n}" for n in range(28, 35)])
        self.assertEqual(ult[-2].get("type"), "setTransform")
        self.assertEqual(ult[-1].text, "reInvincible")

    @unittest.skipUnless(shutil.which("lua"), "Lua interpreter required")
    def test_stage_random_and_double_tap(self):
        subprocess.run(["lua", "-"], cwd=PROJECT, check=True, text=True, input="""
local function noop() end
local pending, sounds, picks, confirmed, taps = {}, {}, {}, {}, {}
local function node()
    return setmetatable({
        getScale=function() return 1 end, getPositionY=function() return 100 end,
        getContentSize=function() return {width=200,height=120} end,
        registerScriptTapHandler=function(self,fn) table.insert(taps,fn) end,
        performWithDelay=function(self,fn,delay) assert(delay>0) table.insert(pending,fn) end,
        addImage=function() return node() end,
    }, {__index=function() return noop end})
end
for _,n in ipairs({'CCLayer','CCLabelBMFont','CCRepeatForever','CCFadeTo','CCMenuItemSprite',
                   'CCSpawn','CCFadeIn','CCScaleTo','CCEaseBackOut','CCEaseSineOut'}) do
    _G[n]={create=node,createWithTwoActions=node}
end
CCTextureCache={sharedTextureCache=node}
display={width=568,height=320,cx=284}
CCPoint,CCRect,CCSize,ccc3=noop,noop,noop,noop
transition={sequence=noop}
ui={newMenu=node}
ns={music={}}
nswos={sprite=node,cover=node,path=noop,textScale=function() return 1 end,
       scale=function() return 1 end,playUiSfx=function(k) table.insert(sounds,k) end}
audio={stopMusic=noop,stopAllSounds=noop,playSound=function(k) table.insert(sounds,k) end}
save={isVoice=function() return true end}
dofile('lua/ui/NswosStageSelect.lua')
local function open()
    taps,pending,sounds,picks,confirmed={},{},{},{},{}
    return NswosStageSelect.create({parent=node(),onSelect=function(id) table.insert(picks,id) end,
        onConfirm=function(id) table.insert(confirmed,id) end})
end
local layer=open()
taps[31]()
taps[31]()
taps[2]()
assert(layer.isConfirming() and #pending==1 and #picks==1)
for i=1,11 do table.remove(pending,1)() end
assert(#pending==0 and #confirmed==1 and #picks==2)
assert(picks[2]==confirmed[1] and picks[2]>=1 and picks[2]<=30)
assert(#sounds==11 and sounds[1]=='click' and sounds[11]=='confirm_seal')
layer=open()
taps[9]()
assert(not layer.isConfirming() and picks[2]==9 and #pending==0)
taps[9]()
table.remove(pending,1)()
assert(confirmed[1]==9 and sounds[2]=='confirm')
""")


if __name__ == "__main__":
    unittest.main()
