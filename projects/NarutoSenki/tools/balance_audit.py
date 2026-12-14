"""Print the NSWOS level-one damage model, including legacy forms, as CSV."""
import csv
import sys

import balance as b


def basic_seconds(action):
    """Base nAttack uses 10 fps. A negative delay shortens the pending frames."""
    seconds = 0
    pending = 0
    for node in action.find("frame"):
        if node.tag == "f":
            pending += 1
            continue
        delay = float(node.text) / 100 if node.get("type") == "setDelay" else 0
        seconds += pending * max(0.01, 0.1 + min(delay, 0)) + max(0, delay)
        pending = 0
    return round(seconds + pending * 0.1, 3)


def rows():
    for hero in sorted(b.HEROES.keys() | b.NOT_ON_CURVE):
        root = b._hero_root(hero)
        acts = b._actions(root)
        stats = b.hero_stats(hero)
        curve = b.HEROES.get(hero)
        issues = {i[0] for i in b.check(hero)} if curve else set()
        slots = b.SKILLS[:4] if hero in b.FOUR_SKILL_HEROES else b.SKILLS
        for slot in ("nAttack", *slots):
            data, events = acts[slot]
            own = b._hits(events)
            direct = own * b._num(data.get("attackValue"))
            spawned = sum(b.summon_damage(v) for t, v in events
                          if t in ("setMon", "setDMon", "setBullet"))
            burn = b.burn_damage(events)
            total = direct + spawned + burn
            cd = effective = target = ""
            status = "basic"
            if slot != "nAttack":
                total = stats[slot]["dmg"]
                cd = stats[slot]["cd"]
                effective = round(b.effective(stats, slot), 2)
                status = "reference"
                if curve:
                    target = round(b.target(hero, slot), 2)
                    status = "ok"
                    if effective < b.UTILITY_FRAC * target and not b.is_stance_skill(hero, slot):
                        status = "utility"
                    if slot in issues:
                        status = "review"
            seconds = basic_seconds(root[7]) if slot == "nAttack" else ""
            rate = round(total / seconds, 2) if seconds else ""
            yield (hero, curve or "legacy", slot, cd, seconds, rate, own, len(list(b.attack_boxes(events))),
                   "+".join(sorted(b.control_hits(events))), direct, spawned, burn,
                   total, effective, target, status, b.poison_damage(hero, slot))


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("hero", "curve", "action", "cd", "basic_seconds", "basic_dps", "own_boxes", "all_boxes", "control",
                     "direct", "entities", "burn", "total", "normalized", "target", "status", "poison"))
    writer.writerows(rows())
