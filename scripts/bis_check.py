#!/usr/bin/env python3
"""Check a BiS list or character report before it goes out. Read-only, stdlib only.

Why this exists: the method in docs/bis-method.md was followed by hand and still produced a wrong
best-in-slot pick, wrong second and third picks, and reports with stats missing (wargame drill 03,
26 Dec 2026). Every one of those was arithmetic or copying, which a script does better than a reader.

What it does, in order:
  A. Pool      read every item table in the gear file(s) into one item pool; nothing may be dropped
  B. Math      score every item, then search every combination of the pool for the best whole set
               per talent build, with hit and Expertise capped and set bonuses counted
  C. Standard  compare the targets and builds with what the published guides pick (profile JSON)
  D. Report    compare a finished report with the pool: every item, every stat, every label

Usage:
  python scripts/bis_check.py --profile data/bis/shaman-enhancement-60.json
  python scripts/bis_check.py --profile <p> --pool local/<log>.md           add a member's own items
  python scripts/bis_check.py --profile <p> --report local/<report>.md|.pdf|.txt
  python scripts/bis_check.py --profile <p> --build 12/34/5 --weapon "Taran Icebreaker"
  python scripts/bis_check.py --selftest    plant the known historical mistakes; each must be caught

Exit code 1 when any ERROR is printed. WARN lines need a sentence in the report, not a fix.
Scores are estimates: the weights come from sims and guides (tier 5), never from Blizzard.
"""
from __future__ import annotations

import argparse
import itertools
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

FLAT = {  # "+N <name>" stats
    "str": "str", "strength": "str", "sta": "sta", "stamina": "sta", "int": "int", "intellect": "int",
    "agi": "agi", "agility": "agi", "spi": "spi", "spirit": "spi", "ap": "ap", "attack power": "ap",
    "spell damage": "sp", "spell power": "sp", "spell damage and healing": "sp", "healing and damage": "sp",
    "damage and healing": "sp", "healing": "heal",
    "healing power": "heal", "armor": "armor", "defense": "def", "fire resistance": "res_fire",
    "nature resistance": "res_nature", "frost resistance": "res_frost", "shadow resistance": "res_shadow",
    "arcane resistance": "res_arcane", "ranged ap": "rap", "ranged attack power": "rap",
}
PCT = {"hit": "hit", "crit": "crit", "expertise": "exp", "haste": "haste", "dodge": "dodge", "parry": "parry",
       "block": "block", "spell hit": "spell_hit", "spell crit": "spell_crit"}
LABEL = {"str": "Str", "sta": "Sta", "int": "Int", "agi": "Agi", "spi": "Spi", "ap": "AP", "sp": "spell damage",
         "heal": "healing", "hit": "% hit", "crit": "% crit", "exp": "% Expertise", "haste": "% haste",
         "dodge": "% dodge", "mp5": "mp5", "dps": "DPS", "speed": "speed"}
# Classic-style item budget costs, used only to spot an item that looks too weak for its slot.
BUDGET = {"str": 1, "agi": 1, "int": 1, "sta": 1, "spi": 1, "ap": 0.5, "rap": 0.4, "sp": 0.86, "heal": 0.45,
          "crit": 14, "hit": 10, "exp": 10, "haste": 10, "dodge": 12, "mp5": 2.5, "def": 1.5}
SLOT_MOD = {"Head": 1.0, "Chest": 1.0, "Legs": 1.0, "Shoulders": 0.77, "Hands": 0.77, "Waist": 0.77, "Feet": 0.77,
            "Wrist": 0.55, "Neck": 0.55, "Back": 0.55, "Ring": 0.55}
ALL_SLOTS = ["Weapon", "Head", "Neck", "Shoulders", "Back", "Chest", "Wrist", "Hands", "Waist", "Legs", "Feet",
             "Ring", "Ring", "Trinket", "Trinket", "Relic"]
TAG = re.compile(r"\[T(\d)[^\]]*\]")


class Out:
    def __init__(self):
        self.errors, self.warns, self.lines = [], [], []

    def say(self, s=""):
        self.lines.append(s)

    def err(self, code, msg):
        self.errors.append((code, msg)); self.lines.append(f"  ERROR {code}: {msg}")

    def warn(self, code, msg):
        self.warns.append((code, msg)); self.lines.append(f"  WARN  {code}: {msg}")


def norm_name(s: str) -> str:
    s = re.sub(r"\*\*|`", "", s)
    s = re.sub(r"\([^)]*\)", "", s)           # "(2H mace)", "(owned)"
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def parse_stats(text: str):
    """'+38 Int, +21 Agi, 1% crit. Chance: x' -> (stats, effects, notes). Nothing is thrown away:
    whatever is not a number-stat becomes a labelled effect or a note."""
    text = TAG.sub("", text).replace("**", "").strip().rstrip(".")
    stats, effects, notes = {}, [], []
    for sent in re.split(r"\.\s+", text):
        sent = sent.strip()
        if not sent:
            continue
        m = re.match(r"(Use|Chance)\s*:\s*(.+)", sent, re.I)
        if m:
            effects.append((m.group(1).capitalize(), m.group(2).strip()))
            continue
        got, rest = {}, []
        for tok in [t.strip() for t in sent.split(",") if t.strip()]:
            m1 = re.fullmatch(r"\+?(\d+(?:\.\d+)?)\s*%\s*([A-Za-z ]+)", tok)
            m2 = re.fullmatch(r"\+(\d+(?:\.\d+)?)\s+([A-Za-z ]+)", tok)
            m3 = re.fullmatch(r"(\d+(?:\.\d+)?)\s+(DPS|speed|mp5)", tok, re.I)
            if m1 and m1.group(2).strip().lower() in PCT:
                got[PCT[m1.group(2).strip().lower()]] = float(m1.group(1))
            elif m2 and m2.group(2).strip().lower() in FLAT:
                got[FLAT[m2.group(2).strip().lower()]] = float(m2.group(1))
            elif m2 and m2.group(2).strip().lower().endswith(" skill"):
                got["skill_" + m2.group(2).strip().lower()[:-6].strip()] = float(m2.group(1))
            elif m3:
                got[m3.group(2).lower()] = float(m3.group(1))
            else:
                rest.append(tok)
        if got:
            stats.update(got)
            notes.extend(rest)
        else:
            notes.append(sent)          # a sentence with no numbers we know: keep it whole
    return stats, effects, notes


def fmt_stats(stats: dict) -> str:
    parts = []
    for k, v in stats.items():
        n = f"{v:g}"
        lab = LABEL.get(k, k)
        parts.append(f"{n}{lab}" if lab.startswith("%") else (f"{n} {lab}" if k in ("dps", "speed", "mp5") else f"+{n} {lab}"))
    return ", ".join(parts)


def read_tables(path: pathlib.Path):
    """Yield one dict per row of every markdown table that has an Item (or Weapon) and a Stats column."""
    text = path.read_text(encoding="utf-8")
    file_tier = None
    m = re.search(r"^Provenance:.*?\[T(\d)", text, re.M)
    if m:
        file_tier = int(m.group(1))
    heading, cols = "", None
    for no, line in enumerate(text.splitlines(), 1):
        if line.startswith("#"):
            heading, cols = line.lstrip("# ").strip(), None
            continue
        if not line.strip().startswith("|"):
            cols = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cols is None:
            low = [c.lower() for c in cells]
            name_col = next((i for i, c in enumerate(low) if c in ("item", "weapon")), None)
            if name_col is not None and "stats" in low:
                cols = {"name": name_col, "stats": low.index("stats"),
                        "slot": low.index("slot") if "slot" in low else None,
                        "done": next((i for i, c in enumerate(low) if c in ("done", "owned")), None),
                        "where": next((i for i, c in enumerate(low) if c in ("where", "source")), None),
                        "weapon_table": low[name_col] == "weapon"}
            continue
        if set(line.strip()) <= set("|-: "):
            continue
        if len(cells) <= max(cols["name"], cols["stats"]):
            continue
        raw_name, raw_stats = cells[cols["name"]], cells[cols["stats"]]
        if not raw_name or raw_stats.lower().startswith("see above"):
            continue
        slot = cells[cols["slot"]] if cols["slot"] is not None else ("Weapon" if cols["weapon_table"] else "")
        slot = re.sub(r"\s*\d+$", "", re.sub(r"\([^)]*\)", "", slot.replace("**", "")).strip()).strip()
        h = heading.lower()
        role = ("raid" if cols["weapon_table"] and "best" in h else "target" if "target" in h else
                "standin" if "stand-in" in h else "owned" if "owns" in h else "other")
        done = cols["done"] is not None and "[x]" in cells[cols["done"]].lower()
        tiers = [int(t) for t in TAG.findall(line)]            # a tag anywhere on the row counts
        stats, effects, notes = parse_stats(raw_stats)
        yield {"name": re.sub(r"\*\*", "", re.sub(r"\([^)]*\)", "", raw_name)).strip(), "key": norm_name(raw_name),
               "slot": slot, "stats": stats, "effects": effects, "notes": notes, "role": role,
               "owned": done or role == "owned" or "(owned)" in raw_name.lower(),
               "where": cells[cols["where"]] if cols["where"] is not None and cols["where"] < len(cells) else "",
               "tier": min(tiers) if tiers else file_tier, "file": path.name, "line": no, "heading": heading,
               "raw": raw_stats, "incomplete": bool(re.search(r"not recorded|unknown|\?\?", raw_stats, re.I))}


def build_pool(files, out: Out):
    pool, rows = {}, []
    for f in files:
        rows.extend(read_tables(f))
    for r in rows:
        cur = pool.get(r["key"])
        if cur is None:
            pool[r["key"]] = dict(r, roles={r["role"]}, seen=[(r["file"], r["line"])])
            continue
        cur["roles"].add(r["role"]); cur["owned"] = cur["owned"] or r["owned"]
        if cur["incomplete"] or r["incomplete"]:
            cur["incomplete"] = cur["incomplete"] and r["incomplete"]
            if not r["incomplete"]:
                cur.update(stats=r["stats"], effects=r["effects"], notes=r["notes"], file=r["file"], line=r["line"])
            continue
        cur["seen"].append((r["file"], r["line"]))
        if not cur["slot"]:
            cur["slot"] = r["slot"]
        a, b = cur["stats"], r["stats"]
        diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k) and not k.startswith("skill_"))
        if diff:
            out.err("A4", f"{cur['name']}: stats differ between {cur['file']}:{cur['line']} and {r['file']}:{r['line']} "
                          f"({', '.join(f'{k} {a.get(k, 0):g} vs {b.get(k, 0):g}' for k in diff)}). One of them dropped or changed a stat.")
        if {l for l, _ in cur["effects"]} != {l for l, _ in r["effects"]}:
            out.err("A3", f"{cur['name']}: Use / Chance labels differ between {cur['file']}:{cur['line']} and {r['file']}:{r['line']}.")
    return pool


def budget(item):
    mod = SLOT_MOD.get(item["slot"])
    if not mod:
        return None
    return sum(BUDGET.get(k, 0) * v for k, v in item["stats"].items()) / mod


def check_pool(pool, prof, out: Out):
    out.say("A. Item pool")
    W = prof["weights"]["default"]["values"]
    unscored = set(prof.get("unscored_stats", []))
    noscore = set(prof.get("no_weight_slots", []))
    by_tier = {}
    inc = sorted(i["name"] for i in pool.values() if i["incomplete"])
    if inc:
        out.warn("A1", f"{len(inc)} item(s) have stats marked as not recorded and are left out of every ranking: {'; '.join(inc)}. "
                       f"Read their tooltips before saying anything beats them.")
    for it in pool.values():
        by_tier.setdefault(it["tier"], []).append(it["name"])
        if it["incomplete"]:
            continue
        if not it["slot"]:
            out.err("A1", f"{it['name']} ({it['file']}:{it['line']}) has no slot.")
        if not it["stats"] and not it["effects"] and not it["notes"]:
            out.err("A1", f"{it['name']} ({it['file']}:{it['line']}) has no stats at all.")
        for k in it["stats"]:
            if k not in W and k not in unscored and k not in ("dps", "speed") and not k.startswith("skill_") and it["slot"] not in noscore:
                out.warn("A6", f"{it['name']}: '{k}' has no weight and is not on the 'shown but not scored' list. Decide which, or the score is wrong.")
        if it["notes"] and it["slot"] not in noscore:
            out.warn("A5", f"{it['name']}: could not read \"{'; '.join(it['notes'])}\" as a stat. Reword it or label it Use / Chance, so it is not lost.")
        if re.search(r"\b(chance|when|on hit|proc)\b", " ".join(it["notes"]), re.I) and it["slot"] not in ("Relic",):
            out.warn("A3", f"{it['name']}: text reads like an effect but has no Use / Chance label: \"{'; '.join(it['notes'])}\".")
    vals = sorted(b for b in (budget(i) for i in pool.values()) if b)
    if len(vals) >= 5:
        med = vals[len(vals) // 2]
        for it in pool.values():
            b = budget(it)
            if b and b < 0.6 * med and not it["incomplete"]:
                out.warn("A2", f"{it['name']} ({it['slot']}) carries {b:.0f} stat points for its slot against a pool median of {med:.0f}. "
                               f"A stat may be missing: open the full tooltip. Listed: {fmt_stats(it['stats'])}.")
    out.say(f"  {len(pool)} items read. " + "; ".join((f"tier {t}" if t else "no source tag") + f": {len(n)}" for t, n in sorted(by_tier.items(), key=lambda x: str(x[0]))))
    weak = [n for t, ns in by_tier.items() if t is None or t >= 3 for n in ns]
    if weak:
        out.warn("A7", f"{len(weak)} of {len(pool)} items rest on a fan database only (tier 3 to 5). Before gold is spent on one, "
                       f"check it against the in-game tooltip, which always wins.")
    return pool


def nonhit_ep(item, W):
    return sum(W.get(k, 0) * v for k, v in item["stats"].items() if k not in ("hit", "exp"))


def set_bonus(names, prof, W):
    ep, notes = 0.0, []
    for s in prof.get("sets", []):
        n = sum(1 for x in names if s["match"].lower() in x.lower())
        for b in s.get("bonuses", []):
            if n >= b["pieces"]:
                ep += sum(W.get(k, 0) * v for k, v in b.get("stats", {}).items())
                notes.append(f"{s['name']} {b['pieces']}-piece")
    return ep, notes


def eval_set(items, build, prof, W, weapon):
    caps = prof["caps"]
    talent_hit = build["hit_from_talents"]
    gear_hit = sum(i["stats"].get("hit", 0) for i in items) + (weapon["stats"].get("hit", 0) if weapon else 0)
    exp = sum(i["stats"].get("exp", 0) for i in items) + (weapon["stats"].get("exp", 0) if weapon else 0)
    usable = max(0.0, min(gear_hit, caps["hit"] - talent_hit))
    bonus, bnotes = set_bonus([i["name"] for i in items], prof, W)
    ep = sum(nonhit_ep(i, W) for i in items) + W.get("hit", 0) * usable + W.get("exp", 0) * min(exp, caps.get("exp", 99)) + bonus
    return {"ep": ep, "gear_hit": gear_hit, "total_hit": gear_hit + talent_hit, "wasted_hit": gear_hit - usable, "bonus": bnotes}


def candidates(pool, prof):
    noscore = set(prof.get("no_weight_slots", []))
    by = {}
    for it in pool.values():
        if it["slot"] in noscore or not it["slot"] or it["roles"] == {"raid"} or it["incomplete"]:
            continue
        by.setdefault(it["slot"], []).append(it)
    return by


def best_set(by, build, prof, W, weapon):
    # Exact pruning, so a large pool still finishes. An item that is in no set and whose hit and
    # expertise score nothing only ever adds its own points, so of those "plain" items just the best
    # one in a slot (best two rings) can be in the best set. Set pieces and scored hit/exp items stay.
    set_keys = [s["match"].lower() for s in prof.get("sets", [])]

    def plain(i):
        return (not any(k in i["name"].lower() for k in set_keys)
                and not (W.get("hit", 0) and i["stats"].get("hit", 0))
                and not (W.get("exp", 0) and i["stats"].get("exp", 0)))

    def prune(items, keep):
        top = sorted((i for i in items if plain(i)), key=lambda i: -nonhit_ep(i, W))[:keep]
        return [i for i in items if not plain(i) or any(i is t for t in top)]

    by = {s: prune(v, 2 if s == "Ring" else 1) for s, v in by.items()}
    slots = [s for s in by if s != "Ring"]
    choices = [by[s] for s in slots]
    rings = list(itertools.combinations(by.get("Ring", []), 2)) or [tuple(by.get("Ring", []))]
    best = None
    for combo in itertools.product(*choices):
        for rp in rings:
            items = list(combo) + list(rp)
            r = eval_set(items, build, prof, W, weapon)
            if best is None or r["ep"] > best[0]["ep"] + 1e-9:
                best = (r, dict(zip(slots, combo)), rp)
    return best


def check_math(pool, prof, out: Out, only_build=None, weapon_name=None, consider=(), ladder=()):
    out.say(""); out.say("B. Scores and whole-set search")
    by = candidates(pool, prof)
    tie = prof.get("tie_ep", 10)
    listed = {}
    for it in pool.values():
        if "target" in it["roles"]:
            listed.setdefault(it["slot"], []).append(it)
    wname = weapon_name or next((i["name"] for i in listed.get("Weapon", [])), None)
    weapon = pool.get(norm_name(wname)) if wname else None
    if wname and not weapon:
        out.err("B0", f"Weapon '{wname}' is not in the pool.")
    missing = sorted(set(ALL_SLOTS) - set(listed))
    if missing:
        out.err("D3", f"No target listed for: {', '.join(missing)}.")
    for s, n in (("Ring", 2), ("Trinket", 2)):
        if len(listed.get(s, [])) not in (0, n):
            out.err("D3", f"{s}: {len(listed.get(s, []))} target(s) listed, {n} slots to fill.")
    thin = sorted(s for s, c in by.items() if len(c) < (4 if s == "Ring" else 3))
    if thin:
        out.warn("B6", f"Fewer than three candidates in the pool for: {', '.join(thin)}. The pick there cannot be re-ranked from our own data, "
                       f"so do not print a second or third choice for those slots unless a named sim or guide gives it.")
    results = {}
    for bname, build in prof["builds"].items():
        if only_build and bname != only_build:
            continue
        out.say(f"  Build {bname} (talents give {build['hit_from_talents']}% hit; weapon: {weapon['name'] if weapon else 'none'})")
        W = prof["weights"]["default"]["values"]
        scor = [i for s, v in listed.items() if s in by for i in v]
        cur = eval_set(scor, build, prof, W, weapon)
        cap = prof["caps"]["hit"]
        mine = bname == prof.get("targets_for", next(iter(prof["builds"])))   # the build the target table was made for
        if not mine:
            out.say(f"    (the target table is written for {prof.get('targets_for', next(iter(prof['builds'])))}; this shows what changes at {bname})")
        if cur["wasted_hit"] > 1e-9 and not mine:
            out.warn("B3", f"{bname}: the listed targets would give {cur['total_hit']:g}% hit, {cur['wasted_hit']:g}% past the {cap:g}% cap.")
        elif cur["wasted_hit"] > 1e-9:
            msg = (f"{bname}: the listed targets give {cur['total_hit']:g}% hit against a cap of {cap:g}%. {cur['wasted_hit']:g}% is wasted, "
                   f"so at least one hit piece is scored too high.")
            ok = next((a for a in prof.get("accepted", []) if a.get("code") == "B3" and a.get("build") == bname
                       and a.get("reason") and a.get("revisit_when")), None)
            if ok:
                out.warn("B3", msg + f" Accepted, reason on file: {ok['reason']} Revisit when: {ok['revisit_when']} Say this in the report.")
            else:
                out.err("B3", msg + " Swap a hit piece, or record under 'accepted' in the profile why the list stays as it is.")
        elif cur["total_hit"] < cap - 1e-9:
            out.warn("B3", f"{bname}: the listed targets reach {cur['total_hit']:g}% hit, {cap - cur['total_hit']:g}% short of the {cap:g}% cap. "
                           f"Say so on the report, with what covers the gap.")
        res, pick, rings = best_set(by, build, prof, W, weapon)
        results[bname] = (res, pick, rings)
        out.say(f"    listed set: {cur['ep']:.1f} EP, {cur['total_hit']:g}% hit.  best set found: {res['ep']:.1f} EP, {res['total_hit']:g}% hit"
                + (f", {res['wasted_hit']:g}% wasted" if res["wasted_hit"] > 1e-9 else "") + (f" ({', '.join(res['bonus'])})" if res["bonus"] else ""))
        chosen = dict(pick); chosen_names = {i["key"] for i in pick.values()} | {i["key"] for i in rings}
        listed_names = {i["key"] for i in scor}
        gain = res["ep"] - cur["ep"]
        if chosen_names != listed_names:
            adds = sorted(pool[k]["name"] for k in chosen_names - listed_names)
            drops = sorted(pool[k]["name"] for k in listed_names - chosen_names)
            msg = (f"{bname}: a better set exists in our own pool by {gain:.1f} EP (about {gain * prof.get('dps_per_ep', 0.2):.1f} DPS, estimate). "
                   f"Use {', '.join(adds)} in place of {', '.join(drops)}.")
            if not mine:
                out.warn("B8", f"{bname}: the targets change at this build. Best set uses {', '.join(adds)} in place of {', '.join(drops)} "
                               f"(+{gain:.1f} EP, estimate). Any report that mentions {bname} must say so.")
            else:
                (out.err if gain > tie else out.warn)("B2", msg + ("" if gain > tie else " Inside the tie band: call it a tie and prefer what the player owns."))
        # rank each slot with the rest of the best set held fixed
        for slot in sorted(by):
            cands = by[slot]
            if len(cands) < 2:
                continue
            rows = []
            if slot == "Ring":
                base = list(pick.values())
                for rp in itertools.combinations(cands, 2):
                    rows.append((eval_set(base + list(rp), build, prof, W, weapon)["ep"], " + ".join(i["name"] for i in rp)))
            else:
                base = [v for s, v in pick.items() if s != slot] + list(rings)
                for c in cands:
                    rows.append((eval_set(base + [c], build, prof, W, weapon)["ep"], c["name"]))
            tnames = {t["name"] for t in listed.get(slot, [])}
            rows.sort(key=lambda r: (-round(r[0], 1), r[1] not in tnames, r[1]))     # on equal scores the listed target comes first
            top = rows[0][0]
            line = "; ".join(f"{i + 1}. {n} ({'best' if i == 0 else 'equal' if top - e < 0.05 else f'-{top - e:.1f}'})" for i, (e, n) in enumerate(rows[:3]))
            flag = "  TIE" if len(rows) > 1 and top - rows[1][0] <= tie else ""
            out.say(f"    {slot:9} {line}{flag}")
            # does the order survive the other sims' weights?
            winners = {}
            for pname, p in prof["weights"].items():
                Wp = dict(prof["weights"]["default"]["values"]); Wp.update(p["values"])
                if slot == "Ring":
                    w = max(itertools.combinations(cands, 2), key=lambda rp: eval_set(base + list(rp), build, prof, Wp, weapon)["ep"])
                    winners[pname] = " + ".join(i["name"] for i in w)
                else:
                    winners[pname] = max(cands, key=lambda c: eval_set(base + [c], build, prof, Wp, weapon)["ep"])["name"]
            if len(set(winners.values())) > 1:
                out.warn("B4", f"{bname} {slot}: the winner changes with the weights ({'; '.join(f'{k}: {v}' for k, v in winners.items())}). "
                               f"Report it as a close call and name both.")
    # what each missing target is worth today, added alone to what the player already owns
    owned = {s: [i for i in v if i["owned"]] for s, v in by.items()}
    owned = {s: v for s, v in owned.items() if v}
    if owned:
        for bname, build in prof["builds"].items():
            if only_build and bname != only_build:
                continue
            W = prof["weights"]["default"]["values"]
            now, npick, nrings = best_set(owned, build, prof, W, weapon)
            empty = sorted(set(by) - set(owned))
            out.say(f"  Owned gear, build {bname}: best owned set is {now['total_hit']:g}% hit. "
                    + (f"No owned item on record for: {', '.join(empty)}." if empty else ""))
            rows = []
            for slot, items in listed.items():
                for t in items:
                    if t["owned"] or slot not in by:
                        continue
                    trial = {s: list(v) for s, v in owned.items()}
                    trial.setdefault(slot, []).append(t)
                    r, _, _ = best_set(trial, build, prof, W, weapon)
                    rows.append((r["ep"] - now["ep"], t["name"], slot, slot in empty))
            asked, extra = set(), set()
            for want in consider:                      # "is this an upgrade for me today?" for any item in the pool
                t = pool.get(norm_name(want))
                if t is None:
                    out.err("B9", f"--consider {want}: not in the item pool. Add its full stats to the gear file first.")
                    continue
                if any(n == t["name"] for _, n, _, _ in rows):
                    asked.add(t["name"]); continue
                if t["slot"] in prof.get("no_weight_slots", []) or t["incomplete"]:
                    out.warn("B9", f"--consider {t['name']}: not scored with weights (weapon, trinket, relic or stats missing). Needs a sim.")
                    continue
                trial = {s: list(v) for s, v in owned.items()}
                trial.setdefault(t["slot"], []).append(t)
                r, _, _ = best_set(trial, build, prof, W, weapon)
                rows.append((r["ep"] - now["ep"], t["name"], t["slot"], t["slot"] in empty)); asked.add(t["name"]); extra.add(t["name"])
            rows.sort(reverse=True)
            for gain, name, slot, unknown in rows:
                note = "  (nothing on record in this slot, so the gain is overstated: confirm what is worn)" if unknown else ""
                tag = "  NO GAIN TODAY" if gain <= 0 else "  tie band" if gain <= tie else ""
                out.say(f"    {gain:+7.1f} EP  {name} ({slot}){'  <- asked about' if name in asked else ''}{tag}{note}")
            if ladder:                                 # wear these in order on top of the owned gear: hit and gain after each
                trial = {s: list(v) for s, v in owned.items()}
                prev = now
                out.say(f"  Ladder, build {bname}: each item added in this order to the owned gear. Start: {now['total_hit']:g}% hit.")
                for want in ladder:
                    t = pool.get(norm_name(want))
                    if t is None or t["incomplete"] or t["slot"] in prof.get("no_weight_slots", []):
                        out.err("B9", f"--ladder {want}: not in the item pool with full stats, or not scored with weights.")
                        continue
                    new_slot = t["slot"] not in trial
                    trial.setdefault(t["slot"], []).append(t)
                    r, pk, rg = best_set(trial, build, prof, W, weapon)
                    worn = any(x is t for x in list(pk.values()) + list(rg))
                    out.say(f"    + {t['name']} ({t['slot']}): {min(r['total_hit'], 99):g}% hit, {r['ep'] - prev['ep']:+.1f} EP, running total {r['ep'] - now['ep']:+.1f}"
                            + ("" if worn else "  NOT WORN in the best set at this point")
                            + ("  (slot had nothing on record: gain overstated)" if new_slot else ""))
                    prev = r
            if any(g <= tie and not u and n not in extra for g, n, _, u in rows):
                out.warn("B7", f"{bname}: at least one listed target is worth nothing or a tie over what the player owns today. "
                               f"Do not make it an early step in the plan, and do not spend currency on it without saying so.")
    ns = [i for i in pool.values() if i["slot"] in prof.get("no_weight_slots", []) and "target" in i["roles"]]
    if ns:
        out.say("  Not scored with weights (weapons, trinkets, relics, procs): " + ", ".join(i["name"] for i in ns))
        out.say("    Their order must come from a named sim or log. If none compares two of them, write 'not ranked'.")
    return results


def debated_slots(prof):
    """Slots where the guides read do not all name the same item: {slot: {item: [guides]}}."""
    res = {}
    for slot, picks in prof.get("published", {}).get("slots", {}).items():
        by, srcs = {}, {p["source"] for p in picks}
        for p in picks:
            for nm in (p["pick"] if isinstance(p["pick"], list) else [p["pick"]]):
                by.setdefault(nm, []).append(p["source"])
        contested = {nm: v for nm, v in by.items() if set(v) != srcs}
        if contested:
            res[slot] = contested
    return res


def check_debates(prof, out: Out):
    """A debated slot or build must carry a written case for every option, so the report can list them all."""
    deb = debated_slots(prof)
    rec = {d["slot"]: d for d in prof.get("debates", [])}
    for slot in list(deb) + [x for x in rec if x not in deb]:
        d = rec.get(slot, {})
        cases = {norm_name(k): (k, v) for k, v in d.get("cases", {}).items() if v}
        options = deb.get(slot, {})
        missing = [nm for nm in options if norm_name(nm) not in cases]
        if missing or len(cases) < 2:
            who = "; ".join(f"{nm}: {', '.join(v)}" for nm, v in options.items()) or "our own check against the guides"
            out.err("C4", f"{slot}: this is debated ({who}) and no case is on file for {', '.join(missing) or 'at least two options'}. "
                          f"Record a case for each option under 'debates' in the profile. The report lists every option with its case.")
            continue
        parts = []
        for key, (name, case) in cases.items():
            by = next((v for nm, v in options.items() if norm_name(nm) == key), None)
            parts.append(f"{name}" + (f" [{', '.join(by)}]" if by else "") + (" (ours)" if norm_name(d.get("ours", "")) == key else "") + f": {case}")
        out.warn("C4", f"{slot}: debated. List every option in the report with its case. " + " | ".join(parts)
                       + (f" | Settled by: {d['settle']}" if d.get("settle") else ""))


def debates_table(prof) -> str:
    """The debated slots as a markdown table, so reports copy it instead of retyping it."""
    deb = debated_slots(prof)
    rows = ["| Slot | Option | Listed by | The case for it |", "|---|---|---|---|"]
    for d in prof.get("debates", []):
        options = deb.get(d["slot"], {})
        for name, case in d.get("cases", {}).items():
            by = next((v for nm, v in options.items() if norm_name(nm) == norm_name(name)), None)
            mark = " (this list)" if norm_name(d.get("ours", "")) == norm_name(name) else ""
            rows.append(f"| {d['slot']} | {name}{mark} | {', '.join(by) if by else '—'} | {case} |")
        if d.get("settle"):
            rows.append(f"| {d['slot']} | *What settles it* | | {d['settle'][0].upper() + d['settle'][1:]} |")
    return "\n".join(rows)


def check_standard(pool, prof, out: Out):
    out.say(""); out.say("C. Against the published guides")
    pub = prof.get("published", {})
    dev = {(d.get("slot") or d.get("build")): d for d in prof.get("deviations", [])}
    if not pub.get("sources"):
        out.warn("C0", "No published guide picks are recorded in the profile, so nothing here can be called standard. "
                       "Record what Icy Veins, Wowhead and at least one more guide pick for each slot and for the talent build.")
    else:
        srcs = [x if isinstance(x, dict) else {"name": x, "read": "direct"} for x in pub["sources"]]
        read = {x["name"]: x for x in srcs if str(x.get("read", "")).startswith(("direct", "summary"))}
        for must in pub.get("must_read", ["Icy Veins", "Wowhead"]):
            if must not in read:
                why = next((x.get("read", "") for x in srcs if x["name"] == must), "no entry")
                out.warn("C0", f"{must} was not read ({why}). Say so in the report; 'matches the guides' means only: {', '.join(sorted(read))}.")
        out.say("  Guides read: " + "; ".join(f"{n} ({x.get('date', 'no date')}, {x.get('read')})" for n, x in sorted(read.items())))
    for bname, b in prof["builds"].items():
        if b.get("standard"):
            out.say(f"  Build {bname}: published by {', '.join(b.get('published_by', [])) or 'NOT RECORDED'}.")
            if not b.get("published_by"):
                out.err("C1", f"Build {bname} is marked standard but no guide is named for it.")
        else:
            need = [k for k in ("standard_build", "changed_points", "reason", "flips_back_when") if not b.get(k)]
            if need:
                out.err("C1", f"Build {bname} is our own variation and is missing: {', '.join(need)}. A home-made build must say what the "
                              f"standard is, exactly which points moved, why, and what would undo it.")
            else:
                out.warn("C1", f"Build {bname} is OUR OWN variation of {b['standard_build']}, not a published build. Changed: {b['changed_points']}. "
                               f"Why: {b['reason']} Label it this way wherever it appears.")
    listed = {}
    for it in pool.values():
        if "target" in it["roles"]:
            listed.setdefault(it["slot"], []).append(it["name"])
    for slot, picks in pub.get("slots", {}).items():
        ours = listed.get(slot, [])
        firsts = {}
        for p in picks:
            for nm in (p["pick"] if isinstance(p["pick"], list) else [p["pick"]]):
                firsts.setdefault(norm_name(nm), []).append(p["source"])
        agree = [o for o in ours if norm_name(o) in firsts]
        odd = [o for o in ours if norm_name(o) not in firsts]
        if not picks:
            out.warn("C2", f"{slot}: no published pick recorded.")
        elif not odd:
            out.say(f"  {slot:9} matches {', '.join(sorted({s for o in agree for s in firsts[norm_name(o)]}))}")
            for o in ours:
                mine_src = set(firsts[norm_name(o)])
                others = [p for p in picks if p["source"] not in mine_src]
                if len(mine_src) * 2 < len(picks):
                    alt = "; ".join(f"{p['source']}: {p['pick'] if isinstance(p['pick'], str) else ' / '.join(p['pick'])}" for p in others)
                    d = dev.get(slot)
                    out.warn("C3", f"{slot}: {o} is the pick of {len(mine_src)} of {len(picks)} guides read ({', '.join(sorted(mine_src))}). "
                                   f"The others: {alt}. Name both in the report."
                                   + (f" Reason on file: {d['reason']} Would flip when: {d['flips_back_when']}" if d and d.get("reason") else
                                      " The case for each is under C4 below." if any(x.get("slot") == slot for x in prof.get("debates", [])) else
                                      " No reason is on file for staying with the minority pick."))
        else:
            std = "; ".join(f"{p['source']}: {p['pick'] if isinstance(p['pick'], str) else ' / '.join(p['pick'])}" for p in picks)
            d = dev.get(slot)
            if d and all(d.get(k) for k in ("reason", "flips_back_when")):
                out.warn("C2", f"{slot}: {', '.join(odd)} departs from the guides ({std}). Reason on file: {d['reason']} "
                               f"Would flip back when: {d['flips_back_when']}")
            else:
                out.err("C2", f"{slot}: {', '.join(odd)} is not what the guides pick ({std}) and no reason is recorded. "
                              f"Either use the standard pick or add a deviation with the reason and what would flip it back.")


def check_report_debates(text, prof, out: Out, name):
    flat = " " + re.sub(r"[^a-z0-9]+", " ", text.lower()) + " "
    for d in prof.get("debates", []):
        for option in d.get("cases", {}):
            if f" {norm_name(option)} " not in flat:
                out.err("D8", f"{name}: {d['slot']} is debated and the report does not name {option}. "
                              f"List every option for a debated slot or build, with the case for each.")


def report_text(path: pathlib.Path) -> str:
    if path.suffix.lower() == ".pdf":
        try:
            return subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
        except Exception:
            from pypdf import PdfReader  # noqa: optional
            return "\n".join(p.extract_text() or "" for p in PdfReader(str(path)).pages)
    return path.read_text(encoding="utf-8")


def tokens(item):
    """The pieces of text a report must show for this item."""
    t = []
    for k, v in item["stats"].items():
        if k.startswith("skill_"):
            continue
        t.append((k, re.compile(rf"(?<![\d.]){re.escape(f'{v:g}')}0?\s*%?\s*{STAT_WORD.get(k, re.escape(k))}", re.I)))
    return t


STAT_WORD = {"str": r"(?:Str\b|Strength)", "sta": r"(?:Sta\b|Stamina)", "int": r"(?:Int\b|Intellect)", "agi": r"(?:Agi\b|Agility)",
             "spi": r"(?:Spi\b|Spirit)", "ap": r"(?:AP\b|Attack Power)", "sp": r"(?:spell damage|spell power)", "heal": r"healing",
             "hit": r"hit", "crit": r"crit", "exp": r"Expertise", "haste": r"haste", "dodge": r"dodge", "mp5": r"mp5",
             "dps": r"DPS", "speed": r"speed", "res_fire": r"Fire Resist"}


def check_report(path, pool, prof, out: Out, deny=()):
    out.say(""); out.say(f"D. Report: {path.name}")
    text = report_text(path)
    source = path.with_suffix(".md")
    if path.suffix.lower() == ".pdf" and source.exists():
        # A PDF built by report_build.py: its rows are checked in the .md it was rendered from, table by table.
        # Here only confirm that nothing was lost on the way to the PDF.
        squash = lambda t: re.sub(r"[^a-z0-9%+.]+", "", t.lower())
        try:                                  # cell by cell, so a wrapped line is not split by the next column
            from pypdf import PdfReader
            text = "\n".join(pg.extract_text() or "" for pg in PdfReader(str(path)).pages)
        except Exception:
            pass
        pdf, lost = squash(text), []
        for r in read_tables(source):
            for piece in [r["name"]] + [c.strip() for c in TAG.sub("", r["raw"]).replace("**", "").split(",")]:
                if squash(piece) and squash(piece) not in pdf:
                    lost.append(f"{r['name']}: {piece.strip()}")
        for miss in lost[:12]:
            out.err("D2", f"{path.name}: in {source.name} but not found in the PDF text: {miss}.")
        out.say(f"  Built from {source.name}: run the check on that file for the row-by-row comparison. "
                f"{len(list(read_tables(source)))} item rows of the .md looked for in the PDF text, {len(lost)} missing.")
        for word in deny:
            if word and re.search(re.escape(word), text, re.I):
                out.err("D7", f"Share copy contains a personal detail from the deny list ('{word[:2]}…').")
        check_report_debates(text, prof, out, path.name)
        return
    flat = re.sub(r"\*\*", "", text)
    names = sorted(pool.values(), key=lambda i: -len(i["name"]))
    found = 0
    if path.suffix.lower() == ".md":
        rows = list(read_tables(path))
        seen = {}
        for r in rows:
            it = pool.get(r["key"])
            if it is None:
                out.err("D1", f"{path.name}:{r['line']} {r['name']} is not in the item pool, so its stats cannot be checked. Add it to the gear file first.")
                continue
            found += 1
            lost = [f"{v:g} {LABEL.get(k, k)}" for k, v in it["stats"].items() if r["stats"].get(k) != v and not k.startswith("skill_")]
            extra = [k for k in r["stats"] if k not in it["stats"] and not k.startswith("skill_")]
            if lost:
                out.err("D2", f"{path.name}:{r['line']} {r['name']}: missing or different from the pool: {', '.join(lost)}.")
            if extra:
                out.err("D2", f"{path.name}:{r['line']} {r['name']}: shows {', '.join(extra)}, which the pool does not have.")
            if {l for l, _ in it["effects"]} - {l for l, _ in r["effects"]}:
                out.err("D4", f"{path.name}:{r['line']} {r['name']}: the Use / Chance label is missing.")
            if not r["slot"] and it["slot"] != "Weapon":
                out.err("D3", f"{path.name}:{r['line']} {r['name']}: no slot shown.")
            prev = seen.setdefault(r["key"], r)
            if prev is not r and prev["stats"] != r["stats"]:
                out.err("D5", f"{r['name']} is shown with different stats at lines {prev['line']} and {r['line']} of the report.")
        want = {}
        for it in pool.values():
            if "target" in it["roles"]:
                want.setdefault(it["slot"], set()).add(it["key"])
        got = {}
        for r in rows:
            if r["role"] == "target":
                got.setdefault(r["slot"], set()).add(r["key"])
        for slot in sorted(set(want) & set(got)):
            if want[slot] != got[slot]:
                out.err("D6", f"{slot}: the report's target ({', '.join(sorted(pool[k]['name'] if k in pool else k for k in got[slot]))}) is not the gear file's "
                              f"target ({', '.join(sorted(pool[k]['name'] for k in want[slot]))}). Change one, and say in the report what changed and why.")
        tslots = [r["slot"] for r in rows if r["role"] == "target"]
        miss = [s for s in dict.fromkeys(ALL_SLOTS) if tslots.count(s) < ALL_SLOTS.count(s)]
        if miss:
            out.err("D3", f"The target page has no row, or too few rows, for: {', '.join(miss)}.")
    else:
        low = flat
        for it in names:
            for m in re.finditer(re.escape(it["name"]), low):
                window = low[m.end(): m.end() + 420]
                nxt = min([window.find(o["name"]) for o in names if o is not it and window.find(o["name"]) > 0] or [len(window)])
                window = window[:nxt]
                if not re.search(r"\d", window):
                    continue          # a mention in running text, not a stat row
                found += 1
                lost = [f"{it['stats'][k]:g} {LABEL.get(k, k)}" for k, rx in tokens(it) if not rx.search(window)]
                if lost:
                    out.err("D2", f"{it['name']} (near \"{window[:50].strip()}\"): not shown: {', '.join(lost)}.")
                for lab, _ in it["effects"]:
                    if not re.search(rf"\b{lab}\b", window, re.I):
                        out.err("D4", f"{it['name']}: the {lab} label is missing where its stats are shown.")
        missing_items = [i["name"] for i in pool.values() if "target" in i["roles"] and i["name"] not in low]
        if missing_items:
            out.err("D3", f"Targets in the pool that the report never names: {', '.join(missing_items)}.")
    for word in deny:
        if word and re.search(re.escape(word), text, re.I):
            out.err("D7", f"Share copy contains a personal detail from the deny list ('{word[:2]}…').")
    out.say(f"  {found} item rows compared with the pool.")
    check_report_debates(text, prof, out, path.name)



def run(args, out: Out):
    prof_path = pathlib.Path(args.profile)
    prof = json.loads(prof_path.read_text(encoding="utf-8"))
    files = [ROOT / prof["gear_file"]] + [pathlib.Path(p) for p in (args.pool or [])]
    out.say(f"BiS check: {prof['spec']} | profile {prof_path.name} | pool: {', '.join(f.name for f in files)}")
    today = args.today or prof.get("checked_on")
    for label, key in (("weights", "weights_checked"), ("item stats", "items_checked")):
        limit = prof.get("last_spec_change" if key == "weights_checked" else "last_item_change")
        if prof.get(key) and limit and prof[key] < limit:
            out.err("B5", f"The {label} were checked on {prof[key]}, before the last change on {limit}. Refresh them first.")
    pool = build_pool(files, out)
    check_pool(pool, prof, out)
    check_math(pool, prof, out, args.build, args.weapon, getattr(args, "consider", None) or [], getattr(args, "ladder", None) or [])
    check_standard(pool, prof, out)
    check_debates(prof, out)
    for r in args.report or []:
        check_report(pathlib.Path(r), pool, prof, out, deny=args.deny or [])
    return pool, prof


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profile"); ap.add_argument("--pool", action="append"); ap.add_argument("--report", action="append")
    ap.add_argument("--build"); ap.add_argument("--weapon"); ap.add_argument("--today")
    ap.add_argument("--consider", action="append", help="an item in the pool: show what it is worth today over the owned gear (repeatable)")
    ap.add_argument("--ladder", action="append", help="items worn in this order on top of the owned gear: shows hit and gain after each (repeatable)")
    ap.add_argument("--debates-table", action="store_true", help="print the debated slots as a markdown table for a report, then exit")
    ap.add_argument("--deny", action="append", help="word that must not appear in a share copy (repeatable)")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        from bis_selftest import selftest
        sys.exit(selftest())
    if not args.profile:
        ap.error("--profile is required")
    if args.debates_table:
        print(debates_table(json.loads(pathlib.Path(args.profile).read_text(encoding="utf-8"))))
        return
    out = Out()
    run(args, out)
    print("\n".join(out.lines))
    print(f"\n{len(out.errors)} error(s), {len(out.warns)} warning(s)")
    sys.exit(1 if out.errors else 0)


if __name__ == "__main__":
    main()
