"""Damage pulses are a subset of the original animation's contact events."""
from pathlib import Path
import sys
import unittest
import xml.etree.ElementTree as ET

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import balance


class BorutoDamageTests(unittest.TestCase):
    def test_control_does_not_roll_damage(self):
        events = [('setControlBox', 'ab_hit'), ('setAttackBox', 'c_hit')]
        self.assertEqual(balance.control_hits(events), {'ab_hit'})
        self.assertEqual(list(balance.attack_boxes(events)), ['c_hit'])

    def test_cast_totals_including_summons(self):
        for hero, slots in {
            'Urashiki': {1: (16, 1622), 4: (28, 2312), 5: (20, 4510)},
            'Toneri': {2: (28, 2240)},
            'Isshiki': {1: (16, 1624)},
            'NarutoBaryon': {0: (5, 600), 4: (18, 3510), 5: (20, 6500)},
            'Code': {0: (4, 360), 3: (10, 2550), 4: (12, 2496), 5: (18, 4554)},
            'Boruto': {4: (11, 2926), 5: (14, 5152)},
            'Borushiki': {4: (29, 2784), 5: (42, 4956)},
            'BorutoTBV': {4: (18, 3546), 5: (18, 6354)},
            'MomoshikiImmortal': {5: (13, 6669)},
            'Eida': {4: (12, 2700), 5: (17, 4783)},
        }.items():
            actions = balance._actions(balance._hero_root(hero))
            for slot, (hits, damage) in slots.items():
                with self.subTest(hero=hero, slot=slot):
                    key = f'skill0{slot}' if slot else 'nAttack'
                    data, events = actions[key]
                    self.assertEqual(len(list(balance.attack_boxes(events))), hits)
                    total = (balance.hero_stats(hero)[key]['dmg'] if slot else
                             int(data['attackValue']) * balance._hits(events))
                    self.assertEqual(total, damage)

    def test_summon_contacts(self):
        for path, index, contacts, pulses, value in [
            ('Mon/UrashikiApiUra', 7, 63, 6, 84),
            ('Kugutsu/EidaDaemon/EidaDaemon', 8, 3, 2, 1125),
        ]:
            action = ET.parse(TOOLS.parent / 'Resources/Unit' / (path + '.xml')).getroot()[index]
            events = [e.get('type') for e in action.find('frame')
                      if e.get('type') in ('setControlBox', 'setAttackBox')]
            self.assertEqual(len(events), contacts)
            self.assertEqual(events.count('setAttackBox'), pulses)
            self.assertEqual(events[0], 'setAttackBox')
            self.assertEqual(events[-1], 'setAttackBox')
            self.assertEqual(int(action.find("data/p[@type='attackValue']").text), value)
