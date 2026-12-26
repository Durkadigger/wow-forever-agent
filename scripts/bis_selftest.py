#!/usr/bin/env python3
"""Fault-injection tests for scripts/bis_check.py. Run: python scripts/bis_check.py --selftest

A clean fixture must pass with no errors. Then each mistake the BiS method has actually made
(docs/bis-method.md section 10, wargame drill 03) is planted one at a time, and the checker must
raise the named error code. A check that cannot catch its own planted fault is not a check.
"""
import argparse
import copy
import json
import pathlib
import tempfile

import bis_check as bc

GEAR = """# Fixture: Enhancement Shaman
Data as of: 2026-12-26 b:1.60.1.71619
Provenance: [T5 fan-itemdb 2026-12-26 b:1.60.1.71619] fixture for the self-test.

## Pre-raid targets
| Slot | Item | Stats | Where |
|---|---|---|---|
| Weapon | The Unstoppable Force (2H mace) | 56.5 DPS, 3.60 speed, +18 Str, +17 Sta, 2% crit. Chance: 1 sec stun | Frostwolf Clan Exalted |
| Head | Black Dragonscale Helm | +38 Int, +21 Agi, 1% crit | Leatherworking |
| Neck | Mark of Fordring | +26 AP, 1% crit | Quest |
| Shoulders | Spaulders of The Five Thunders | +10 Str, +11 Int, +11 Sta, +8 spell damage, 1% Expertise | Tier 0.5 |
| Back | Arcanoweave Cloak | +8 Int, +16 spell damage, 1% hit | 75 Reals |
| Chest | Chain of The Five Thunders | +16 Str, +17 Int, +17 Sta, +18 spell damage, 1% crit | Tier 0.5 |
| Wrist | Bands of The Five Thunders | +9 Str, +9 Int, +10 Sta, +9 spell damage | Tier 0.5 |
| Hands | Fists of The Five Thunders | +9 Str, +10 Int, +10 Sta, +9 spell damage, 1% crit | Tier 0.5 |
| Waist | Girdle of The Five Thunders | +10 Str, +11 Int, +11 Sta, +8 spell damage, 1% hit | Tier 0.5 |
| Legs | Ironfeather Leggings | +18 Int, +38 spell damage, 1% crit | Leatherworking |
| Feet | Treads of The Five Thunders | +12 Str, +12 Int, +13 Sta, +13 spell damage, 4 mp5 | Tier 0.5 |
| Ring | Don Julio's Band | +14 AP, +10 Sta, 1% hit, 1% crit | Frostwolf Clan Exalted |
| Ring | Painweaver Band | +12 AP, +9 Sta, 1% crit | General Drakkisath |
| Trinket | Blackhand's Breadth | 1% crit. Use: +5% crit on one target for 20 sec, 5 min cooldown | Quest |
| Trinket | Heart of Wyrmthalak | +13 Fire Resistance. Chance: 112-168 Fire damage | Overlord Wyrmthalak |
| Relic | Totem of the Maelstrom | Lightning Bolt can also trigger Maelstrom Weapon | 50 Reals |

## Stand-ins
| Slot | Item | Stats | Where |
|---|---|---|---|
| Head | Face of The Five Thunders | +16 Str, +17 Int, +17 Sta, +14 spell damage, 1% crit, 2 mp5 | Tier 0.5 |
| Neck | Nacreous Shell Necklace | +8 Int, +7 Sta, +9 spell damage, 1% hit | Cannon Master Willey |
| Legs | Blademaster Leggings | +24 AP, 1% hit, 1% crit, 2% dodge | The Beast |
| Feet | Windreaver Greaves | +20 Agi, +4 Int, 1% hit | Kirtonos the Herald |
| Ring | Channeler's Ring | +14 Int, +9 spell damage, 1% hit | 75 Reals |
| Ring | Blackstone Ring | +20 AP, +6 Sta, 1% hit | Princess Theradras |
"""

PROFILE = {
    "spec": "self-test fixture", "gear_file": "", "checked_on": "2026-12-26", "weights_checked": "2026-12-26",
    "items_checked": "2026-12-26", "last_spec_change": "2026-12-15", "last_item_change": "2026-12-14",
    "caps": {"hit": 8, "exp": 6.5}, "tie_ep": 10, "dps_per_ep": 0.2,
    "weights": {"default": {"values": {"ap": 1, "str": 2.2, "int": 2.2, "agi": 1.6, "sp": 1.5, "crit": 40.7, "hit": 77, "exp": 50.2, "haste": 25.2}}},
    "unscored_stats": ["sta", "spi", "mp5", "dodge", "res_fire"], "no_weight_slots": ["Weapon", "Trinket", "Relic"],
    "sets": [{"name": "The Five Thunders", "match": "of The Five Thunders", "bonuses": [{"pieces": 6, "stats": {"sp": 23}}]}],
    "builds": {"12/34/5": {"hit_from_talents": 5, "standard": False, "standard_build": "17/34/0",
                           "changed_points": "5 points from Elemental to Tidal Focus", "reason": "covers missing hit.",
                           "flips_back_when": "gear gives 8% hit"}},
    "published": {"sources": ["Guide A", "Guide B"],
                  "slots": {"Head": [{"source": "Guide A", "pick": "Black Dragonscale Helm"}, {"source": "Guide B", "pick": "Black Dragonscale Helm"}],
                            "Feet": [{"source": "Guide A", "pick": "Treads of The Five Thunders"}]}},
    "deviations": [],
}


def run_case(tmp, gear=GEAR, profile=None, report=None, report_name="report.md", second=None, deny=None):
    prof = copy.deepcopy(profile or PROFILE)
    g = tmp / "gear.md"; g.write_text(gear, encoding="utf-8")
    prof["gear_file"] = str(g)
    pp = tmp / "profile.json"; pp.write_text(json.dumps(prof), encoding="utf-8")
    args = argparse.Namespace(profile=str(pp), pool=None, report=None, build=None, weapon=None, today=None, deny=deny)
    if second is not None:
        s = tmp / "second.md"; s.write_text(second, encoding="utf-8"); args.pool = [str(s)]
    if report is not None:
        r = tmp / report_name; r.write_text(report, encoding="utf-8"); args.report = [str(r)]
    out = bc.Out()
    bc.run(args, out)
    return out


def swap(text, old, new):
    assert text.count(old) >= 1, f"fixture no longer contains: {old}"
    return text.replace(old, new, 1)


def selftest():
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="bis_selftest_"))
    plain = "\n".join(l.replace("|", "   ") for l in GEAR.splitlines() if not set(l.strip()) <= set("|-: "))
    feet_swapped = swap(swap(GEAR, "| Feet | Treads of The Five Thunders | +12 Str, +12 Int, +13 Sta, +13 spell damage, 4 mp5 | Tier 0.5 |",
                                   "| Feet | Windreaver Greaves | +20 Agi, +4 Int, 1% hit | Kirtonos the Herald |"),
                        "| Feet | Windreaver Greaves | +20 Agi, +4 Int, 1% hit | Kirtonos the Herald |\n| Ring | Channeler",
                        "| Feet | Treads of The Five Thunders | +12 Str, +12 Int, +13 Sta, +13 spell damage, 4 mp5 | Tier 0.5 |\n| Ring | Channeler")
    p_dev = copy.deepcopy(PROFILE); p_dev["published"]["slots"]["Head"] = [{"source": "Guide A", "pick": "Face of The Five Thunders"}]
    p_dev_ok = copy.deepcopy(p_dev); p_dev_ok["deviations"] = [{"slot": "Head", "reason": "Mental Dexterity makes +38 Int worth more.", "flips_back_when": "Mental Dexterity is cut again"}]
    p_build = copy.deepcopy(PROFILE); p_build["builds"]["12/34/5"].pop("reason")
    p_stale = copy.deepcopy(PROFILE); p_stale["weights_checked"] = "2026-11-08"
    p_two = copy.deepcopy(PROFILE); p_two["targets_for"] = "12/34/5"
    p_two["builds"]["17/34/0"] = {"hit_from_talents": 0, "standard": True, "published_by": ["Guide A"]}
    p_min = copy.deepcopy(PROFILE)
    p_min["published"]["slots"]["Feet"] = [{"source": "Guide A", "pick": "Treads of The Five Thunders"},
                                           {"source": "Guide B", "pick": "Bloodmail Boots"}, {"source": "Guide C", "pick": "Bloodmail Boots"}]
    p_deb = copy.deepcopy(p_min)
    p_deb["debates"] = [{"slot": "Feet", "ours": "Treads of The Five Thunders", "settle": "the Bloodmail Boots tooltip",
                         "cases": {"Treads of The Five Thunders": "Sixth set piece.", "Bloodmail Boots": "Two of three guides list them."}}]
    p_unread = copy.deepcopy(PROFILE)
    p_unread["published"]["sources"] = [{"name": "Wowhead", "read": "direct", "date": "2026-12-16"}, {"name": "Icy Veins", "read": "not read: HTTP 403"}]
    p_acc = copy.deepcopy(PROFILE)
    p_acc["accepted"] = [{"code": "B3", "build": "12/34/5", "reason": "It is the published pair.", "revisit_when": "a sim says otherwise"}]
    cases = [
        # name, expected code (None = must be clean), keyword the message must contain, kwargs
        ("clean fixture, markdown report", None, "", dict(report=GEAR)),
        ("clean fixture, plain-text report (as from a PDF)", None, "", dict(report=plain, report_name="report.txt")),
        ("helm listed without +38 Int in the report (the 24 Dec mistake)", "D2", "Black Dragonscale Helm", dict(report=swap(GEAR, "+38 Int, +21 Agi", "+21 Agi"))),
        ("Tier 0.5 chest listed without Sta in the report", "D2", "Chain of The Five Thunders", dict(report=swap(GEAR, "+17 Int, +17 Sta, +18", "+17 Int, +18"))),
        ("same omission in a PDF-style text report", "D2", "Black Dragonscale Helm", dict(report=swap(plain, "+38 Int, +21 Agi", "+21 Agi"), report_name="report.txt")),
        ("Chance label dropped from a proc", "D4", "Unstoppable Force", dict(report=swap(GEAR, "Chance: 1 sec stun", "1 sec stun"))),
        ("Use label dropped in a PDF-style report", "D4", "Blackhand", dict(report=swap(plain, "Use: +5% crit", "+5% crit"), report_name="report.txt")),
        ("a slot row missing from the target page", "D3", "Neck", dict(report=swap(GEAR, "| Neck | Mark of Fordring | +26 AP, 1% crit | Quest |\n", ""))),
        ("item in the report that is not in the pool", "D1", "Band of Nowhere", dict(report=GEAR + "| Ring | Band of Nowhere | +10 Str | x |\n")),
        ("one item, two different stat lines in one report", "D5", "Blackstone Ring", dict(report=GEAR + "| Ring | Blackstone Ring | +12 AP, +6 Sta, 1% hit | x |\n")),
        ("report names a different target from the gear file", "D6", "Feet", dict(report=feet_swapped)),
        ("personal detail left in a share copy", "D7", "", dict(report=GEAR + "\nFor Examplename\n", deny=["Examplename"])),
        ("helm stored without +38 Int in the pool itself", "A2", "Black Dragonscale Helm", dict(gear=swap(GEAR, "+38 Int, +21 Agi", "+21 Agi"))),
        ("two sources disagree on an item's stats", "A4", "Chain of The Five Thunders", dict(second=swap(GEAR, "+16 Str, +17 Int, +17 Sta", "+16 Str, +17 Sta"))),
        ("boots chosen without counting hit (Windreaver as target)", "B2", "Treads of The Five Thunders", dict(gear=feet_swapped)),
        ("hit past the cap scored at full value", "B3", "wasted", dict(gear=swap(GEAR, "| Ring | Painweaver Band | +12 AP, +9 Sta, 1% crit |", "| Ring | Painweaver Band | +12 AP, +9 Sta, 1% crit, 1% hit |"))),
        ("the same over-cap list with its reason recorded is allowed", None, "", dict(gear=swap(GEAR, "| Ring | Painweaver Band | +12 AP, +9 Sta, 1% crit |", "| Ring | Painweaver Band | +12 AP, +9 Sta, 1% crit, 1% hit |"), profile=p_acc)),
        ("stat with no weight silently ignored", "A6", "parry", dict(gear=swap(GEAR, "+26 AP, 1% crit | Quest", "+26 AP, 1% crit, 2% parry | Quest"))),
        ("weights older than the last change to the spec", "B5", "weights", dict(profile=p_stale)),
        ("target differs from the guides with no reason given", "C2", "Head", dict(profile=p_dev)),
        ("same difference with a recorded reason is allowed", None, "", dict(profile=p_dev_ok)),
        ("home-made build with no stated reason", "C1", "12/34/5", dict(profile=p_build)),
        ("our pick is what only a minority of the guides list", "C3", "Bloodmail Boots", dict(profile=p_min)),
        ("a guide that must be read was not read", "C0", "Icy Veins", dict(profile=p_unread)),
        ("the guides disagree on a slot and no case is written for each side", "C4", "Bloodmail Boots", dict(profile=p_min)),
        ("a debated slot with a case for each side, both named in the report, is allowed", None, "", dict(profile=p_deb, report=GEAR + "\nFeet is debated: Treads of The Five Thunders or Bloodmail Boots.\n")),
        ("report leaves out the other side of a debated slot", "D8", "Bloodmail Boots", dict(profile=p_deb, report=GEAR)),
        ("a second build the listed targets do not fit", "B8", "17/34/0", dict(profile=p_two)),
        ("a second build that cannot reach the hit cap", "B3", "short", dict(profile=p_two)),
    ]
    bad = 0
    for name, code, word, kw in cases:
        out = run_case(tmp, **kw)
        found = out.errors + out.warns
        if code is None:
            ok = not out.errors
            detail = "" if ok else "; ".join(f"{c}: {m[:90]}" for c, m in out.errors)
        else:
            ok = any(c == code and word.lower() in m.lower() for c, m in found)
            detail = "" if ok else "raised only: " + (", ".join(sorted({c for c, _ in found})) or "nothing")
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  -> expects {code}" if code else "  -> expects no errors") + (f"  [{detail}]" if detail else ""))
    print(f"\n{len(cases) - bad} of {len(cases)} planted cases behaved as expected")
    return 1 if bad else 0
