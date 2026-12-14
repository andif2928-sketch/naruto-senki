"""Run the HUD health update against a minimal progress timer without Android."""
import pathlib
import shutil
import subprocess
import tempfile
import unittest


@unittest.skipUnless(shutil.which("c++"), "requires a C++ compiler")
class HudHealthTest(unittest.TestCase):
    def test_full_damage_heal_and_repeated_updates(self):
        source = (pathlib.Path(__file__).resolve().parents[2] / "Classes/HudLayer.cpp").read_text()
        start = source.index("void HudLayer::setHPLose(")
        method = source[start:source.index("\n}", start) + 2]
        program = r"""
#include <algorithm>
#include <cassert>
#include <cstdint>
#define MAX std::max
#define MIN std::min
struct CCProgressFromTo {
    float from, to;
    static CCProgressFromTo create(float, float a, float b) { return {a,b}; }
};
struct Timer {
    float shown = 100;
    int starts = 0;
    bool running = false;
    CCProgressFromTo action{};
    float getPercentage() { return shown; }
    void stopAllActions() { running = false; }
    void runAction(CCProgressFromTo a) { action = a; ++starts; running = true; }
    void step(float t) { if (running) shown = action.from + (action.to-action.from)*t; }
};
struct Player { uint32_t hp = 9500; uint32_t getHP() { return hp; } };
struct Layer { Player* currentPlayer; };
struct Label { uint32_t value = 0; void setString(uint32_t hp) { value = hp; } };
uint32_t to_cstr(uint32_t hp) { return hp; }
struct HudLayer {
    bool status_hpbar = true;
    float _hpFillTarget = 100;
    Timer timer;
    Timer* _hpFill = &timer;
    Label label;
    Label* hpLabel = &label;
    Player player;
    Layer layer{&player};
    Layer* getGameLayer() { return &layer; }
    void setHPLose(float);
};
""" + method + r"""
int main() {
    HudLayer hud;
    auto& bar = hud.timer;
    for (int i = 0; i < 120; ++i) hud.setHPLose(1);
    assert(bar.starts == 0 && bar.shown == 100 && hud.label.value == 9500);
    hud.setHPLose(.5f);
    bar.step(.5f);
    assert(bar.shown == 75);
    hud.setHPLose(.5f);
    assert(bar.starts == 1);
    hud.setHPLose(1);
    bar.step(.5f);
    assert(bar.shown == 87.5f);
    bar.step(1);
    hud.setHPLose(0);
    hud.setHPLose(1);
    assert(!bar.running && bar.shown == 100);
    hud.player.hp = 10000;
    hud.setHPLose(1);
    assert(hud.label.value == 10000);
    hud.setHPLose(-1);
    bar.step(1);
    assert(bar.shown == 0);
    hud.setHPLose(2);
    bar.step(1);
    assert(bar.shown == 100);
}
"""
        with tempfile.TemporaryDirectory() as tmp:
            exe = str(pathlib.Path(tmp) / "health")
            subprocess.run(["c++", "-std=c++17", "-x", "c++", "-", "-o", exe],
                           input=program, text=True, check=True)
            subprocess.run([exe], cwd=tmp, check=True)
