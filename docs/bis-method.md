# WoW Forever — BiS Method and Report Format

Data as of: 2026-12-26 (live client 1.60.1, hotfixes through 2026-12-23; checker and standard-guide rule added after wargame drill 03)
Source: the process used to build an Enhancement Shaman pre-raid report, Dec 24-26, 2026, including the mistakes found along the way. Example numbers come from `knowledge/gear/shaman-enhancement-60.md`, which carries the tags.

This is a procedure, not game data. `docs/sop-provenance.md` still decides which value wins: tier 1-2 beats tier 3-5. Sims and guide lists are tier 5, so call their results estimates.

**Read this file before** building any BiS list, answering "is this an upgrade?", or making a character report. It applies to every class. Class facts belong in `knowledge/`, not here.

---

## 1. The short version

1. Lock down **who** the list is for: class, spec, exact talents, role, content, faction.
2. Check the **patch**. Throw out anything older than the last change to that spec.
3. Read the **talents** to learn what each stat is worth to this build.
4. Find the **caps** and how much the talents already cover.
5. Get **stat weights** from at least two sims.
6. Gather **candidates** for each slot from at least three lists.
7. Check **every full tooltip** against an item database.
8. **Score** each item, counting hit only up to the cap.
9. Check the **whole set together**: set bonuses, total hit, procs.
10. **Settle conflicts** and say where sources disagree.
11. **Compare with the published guides.** Stay with the standard unless the numbers say otherwise, and explain every departure.
12. Add **where it comes from**, the odds, the cost and stand-ins.
13. Compare with what the player **is wearing now** and put the steps in order.
14. **Run the checker** (`scripts/bis_check.py`), fix every error, then write the report and run it again on the finished report.

**Three rules that came out of drill 03:**

- **One copy of every item.** Stats are typed once, into the gear file's tables. Scores and reports are produced from that copy. Never retype a stat line from memory or from a guide table.
- **A script does the arithmetic.** Scores, hit totals and rankings come from `scripts/bis_check.py`, not from adding in your head.
- **Published guides are the default.** A home-made pick or build is allowed only with its reasons written down (step 11).

---

## 2. Terms

| Term | Meaning |
|---|---|
| **BiS** | Best in slot. The best item for a slot **for one exact build, in one phase, with one set around it** |
| **Raid BiS** | Best from everything available now, raids included |
| **Pre-raid BiS** | Best without raid drops: dungeons, quests, crafting, Auction House, reputation, PvP, dungeon currency |
| **Target** | The pre-raid item this player should work toward |
| **Stand-in** | Good enough to wear until the target drops |
| **Cap** | The point where more of a stat does nothing |
| **Stat weight** | What 1 point of a stat is worth, compared with a base stat |
| **EP** | Equivalence points: an item's total value in that base stat |

**Never present BiS as one fixed list.** Change the talents, hit or phase and the list changes.

**Label odd cases.** PvP Rank 14 weapons and Exalted rewards aren't raid drops but can take weeks. Say so.

---

## 3. Gather this first

**Ask only for what you can't find.** Check the member's `CLAUDE.local.md` and `local/characters/` before asking.

| Need | Why |
|---|---|
| Class, spec and **a talent screenshot** | Sets caps and stat values |
| Role and content: raid, dungeon, farming, PvP | Changes the weights |
| Level and faction | Some rewards are one faction only |
| Ruleset | Auction prices differ. Plague is Normal, Horde. Ask for the region |
| **Character-sheet photo of current gear** | You can't call something an upgrade without it |
| Items in the bank | Tier pieces and off-spec gear hide there |
| Gold, Reals, reputations | Decides what is realistic now |
| Professions | Some items are crafter-only |
| Other Shamans, Paladins and so on in the raid | Raid buffs change stat values |

If gear is missing, write **"not confirmed"**. Don't assume an old item is still worn.

---

## 4. How a spec decides its gear

This is the part most lists skip. **Talents come first, stats second, items last.**

### 4.1 Reading a build

`12/34/5` is the points in each talent tree, in the order the game shows them. For a Shaman that is Elemental / Enhancement / Restoration. A level 60 has 51 points. Two players can share a spec name and still need different gear, so always use the exact build.

### 4.2 Ask these questions of every build

| Question | What it changes |
|---|---|
| Does a talent **turn one stat into another**? | That stat becomes much better |
| Does a talent **give hit**? | Less hit needed from gear |
| Does a **crit trigger something**? | Crit is worth more |
| What does damage scale from: weapon, Attack Power or spell damage? | Decides whether the weapon matters most |
| Does the build want a **slow or fast weapon**, or a certain type? | Rules weapons in or out |
| Are there **procs** per hit or per minute? | Attack speed matters |
| Does it **run out of mana**? | Int, mp5 and Spirit gain value |
| Which stats do **raid buffs** multiply? | Strength gains with Blessing of Kings, for example |

### 4.3 Worked example: Enhancement Shaman

| Talent | Effect | What it does to gear |
|---|---|---|
| Mental Dexterity 3/3 | Attack Power equal to 100% of Int | Int becomes a damage stat |
| Mental Quickness 2/2 | Spell damage up to 30% of Int | Int gets better again |
| Tidal Focus 5/5 | +5% hit | Only 3% hit needed from gear, not 8% |
| Flurry 5/5 | Crits speed up attacks | Crit gains value |
| Elemental Devastation 3/3 | Spell crits add melee crit | Supports casting Flame Shock and Earth Shock |
| Stormstrike, Windfury | Big weapon hits | Slow two-hander wins |

**Result:** Black Dragonscale Helm (+38 Int, +21 Agi, 1% crit) looks like caster gear and is the best pre-raid helm. Without Mental Dexterity it would not be.

**Same player, different build:** 17/34/0 has no Tidal Focus. All 8% hit must come from gear, so hit neck, boots and rings beat the pieces used at 12/34/5.

### 4.4 Talents that change gear, by class

Starter list from Dec 2026 guides. **Confirm on the live tree before using.**

| Class | Talent | Gear effect |
|---|---|---|
| Shaman | Tidal Focus | Up to 5% hit |
| Shaman | Mental Dexterity, Mental Quickness | Int becomes Attack Power and spell damage |
| Hunter | Careful Aim | Int becomes ranged Attack Power, 1 per point at 5/5 |
| Hunter | Surefooted | Gives hit, deep in Survival. Beast Mastery builds don't reach it |
| Priest | Shadow Focus | Up to 5% hit for Shadow |
| Priest | Holy Precision | Up to 18% hit on Smite, Holy Fire and Penance |
| Druid | Nature's Reach | Adds 4% hit. One guide hasn't confirmed it for cat attacks |
| Druid | Heart of the Wild | Raises Strength's value in cat, Stamina's in bear |
| Warlock | Suppression | Up to 5% hit |

---

## 5. Sources and how far to trust them

Keep the ranking in `sources.md`. For BiS work, use each type for what it's good at.

| Use | For | Watch out for |
|---|---|---|
| Blizzard hotfix notes | What changed, and when | Intent isn't the same as the result. Check sims after |
| Item databases (Wowhead, Out of Games, ForeverChanges) | **Full tooltips and drop chances** | Pages saved before Dec 14 show lower item levels on many raid items |
| Sims (wowsims, SixtySim, MythicSim) | Weights and close calls | Each assumes its own talents, race, buffs and hit |
| Guide lists (Wowhead, Icy Veins, ConquestCapped, Method, Timesaver) | Candidates and consensus | Can be old, copied or missing stats |
| Raid logs | What good players actually do | Top players have better gear and groups |
| Auction sites, Gold Capped | Prices | Match region, ruleset and faction |
| Boosting and gold-selling sites | Leads only | Verify everything |

**For every source, write down:** date, talents assumed, race, faction, hit level, and whether the fight is one target or many.

**Known problem:** ConquestCapped's item tables left Int and Sta off most Enhancement gear. That caused several wrong answers. Use it for picks, never for stats.

---

## 6. The process

### Step 1. Lock the context

Write one line at the top, for example: *Enhancement Shaman, 12/34/5, level 60 Horde, single-target raid damage, Phase 1, pre-raid gear.*

### Step 2. Check the patch

Find the last hotfix that touched this spec. Ignore weights and lists older than that. Enhancement changed on Nov 10, so anything earlier overrates Int.

### Step 3. Read the talents

Answer the questions in 4.2. Note every talent that gives hit or converts a stat.

### Step 4. Set the caps

| Type | Raid boss cap |
|---|---|
| Melee and ranged hit | 8% |
| Spell hit | 17% |
| Dual-wield plain swings | 27%. Don't chase it |
| Expertise, from behind | About 6.5% |
| Expertise, from the front (tanks) | About 14% |

**Hit needed from gear = cap - hit from talents.**

Level 60 mobs need only about 5% melee hit, so farming and dungeon lists can differ from raid lists.

### Step 5. Get stat weights

- Use **at least two sims** and convert them to the same base.
- Base stat is Attack Power for melee, ranged Attack Power for Hunters, spell damage for casters, healing for healers.
- Conversions: 14 crit rating = 1% crit. 10 hit rating = 1% hit. 10 haste rating = 1% haste.
- If the sims are within about 5% on a stat, call it a tie.
- If they differ a lot, find out why. It's usually the talents or the hit level.

**A sim run at the hit cap shows hit as worth 0.** That doesn't mean hit is worthless to a player below the cap. Find a weight measured below it.

### Step 6. List the candidates

For each slot, take the picks from **at least three lists**, plus the runners-up. Icy Veins and Wowhead are always two of them. Count how often each appears.

- **Write each guide's pick into the profile** (`data/bis/<spec>.json`, under `published`), with the guide's name and date. Step 11 and the checker need it.
- **Put the runners-up in the gear file with full stats.** A second or third choice can only be printed for a slot that has at least three items with stats in the pool. An item named without stats is "not ranked", never "second".

Add:

- What the player already owns, bank included
- Tier pieces, in **every version** for the spec
- Crafted and Auction House items
- Reputation, PvP and dungeon-currency rewards

### Step 7. Verify every tooltip

Open the **full tooltip** on an item database. Record all of it: every stat, armor type, speed, unique tag, binding, level, class limits, and whether each effect is always on, a use, or a chance.

- Two sources must agree, or the player's own screenshot settles it. **The in-game tooltip always wins.**
- If an item looks oddly weak or strong, a stat is probably missing.
- Check that the class can wear it and the faction can get it.

### Step 8. Score each item

**Score = the sum of each stat x its weight.** Count hit only up to what is still missing:

`usable hit = the smaller of (item hit) and (cap - hit from everything else)`

```python
W = dict(ap=1, str=2.2, int=2.2, agi=1.6, sp=1.5, crit=40.7, hit=77, exp=50.2, haste=25.2)  # Enhancement, Dec 2026

def score(item, hit_elsewhere, cap=8, weights=W):
    """hit_elsewhere = total hit without this item, talents included."""
    room = max(0, cap - hit_elsewhere)
    s = dict(item)
    s["hit"] = min(s.get("hit", 0), room)
    return sum(weights.get(k, 0) * v for k, v in s.items())   # a stat with no weight scores 0; it stays on the item
```

**Never delete a stat to make the scoring work.** Stamina, mp5, dodge and resistances have no damage weight. They score 0 and still appear in the report. List them in the profile under `unscored_stats` so the checker knows the 0 is on purpose. The first version of this function crashed on those stats, which is how they came to be dropped from item lines.

This function is for one item. **The real answer comes from the whole set** (step 9), which `scripts/bis_check.py` works out by trying every combination in the pool.

Do **not** score these with weights:

- **Weapons.** Damage and speed matter more than stats. Use a sim.
- **Procs, use effects and trinkets.** Use a sim or logs.
- **Set bonuses.** Add them in step 9.

### Step 9. Check the whole set

The best items one by one are not always the best set. **Do this once for every talent build the report mentions**, because the hit that talents give changes the answer.

1. Add up total hit. Over the cap? Swap a hit piece for a stronger one. Under the cap with nothing left to add? Say so, and say what covers the gap.
2. Count set pieces. Does one swap gain or lose a bonus?
3. Try the likely combinations and compare **totals**, not single slots.
4. Check for unique-equipped clashes and one-only quest rewards.

**Example:** both of these keep the 6-piece Five Thunders bonus at 8% hit.

| Pair | Score |
|---|---|
| Black Dragonscale Helm (158) + Treads of The Five Thunders (72) | **230** |
| Face of The Five Thunders (134) + Windreaver Greaves (41) | 175 |

The second pair was on the list first, because each slot was looked at alone.

**Found by drill 03:** the Enhancement target table had four hit pieces. At 12/34/5 that is 9% hit, 1% wasted, and the second hit ring scored lower than a ring the player already owned. At 17/34/0 the same table reached 4% of the 8% needed, and no combination of pre-raid items in the pool passed 7%. Both had been printed in reports. Neither is visible one slot at a time.

**Two rings and two trinkets are one decision.** Rank them as pairs.

### Step 10. Settle conflicts

| Situation | Do this |
|---|---|
| Lists and sims agree | Use it |
| Within about 0.5% | Call it a tie. Pick the easier one to get |
| Sims disagree | Prefer the one closest to the player's talents and hit |
| Guides disagree with sims | Check dates and assumptions, then favor the newer sim |
| Your score disagrees with everyone | Assume a mistake. Recheck the tooltip and weights |
| No sim exists | Say so. Label it an estimate |

**Always tell the player about a real disagreement** and what would change the answer. If you think the guides missed something, show the math.

### Step 11. Compare with the published guides

The standard accepted build and list are the default. This step exists because a home-made answer can be internally consistent and still wrong.

1. **Talent build.** Name the build the guides publish and who publishes it. If the report uses anything else, it is **our own variation** and must say, on the page where it appears:
   - the standard build it started from,
   - exactly which points moved, from which talent to which,
   - why, with the numbers,
   - whether it has been simmed,
   - what would make the player go back to the standard.
2. **Each slot.** Compare the target with what Icy Veins, Wowhead and at least one other guide pick.
   - Same as the guides: nothing to add.
   - Different, or the pick of only a minority of the guides: write a deviation in the profile with the reason and what would flip it back, and print both the standard pick and ours in the report. If the gap is inside the tie band, **use the standard pick**.
   - A guide list is written for that guide's build. If the member runs a different build, the published list can waste a stat there (hit over the cap). Keep the published pick when the cost is a tie, record it under `accepted` in the profile with the reason, and say it in the report.
3. **How far is too far.** One or two slots that differ for a stated reason (the player's exact hit, an item they own) is normal. If more than about a quarter of the slots or more than 5 talent points differ from every published list, stop and recheck the weights and tooltips before going further. Step 10 already says it: when your score disagrees with everyone, assume a mistake.
4. **Where there is a debate, list every option and the case for each.** A slot or build is debated when the guides read do not all name the same thing, or when our own whole-set check disagrees with them. For each one the report shows every option, who lists it, the case for it with numbers, which one this list uses, and what would settle it. Write the cases once, under `debates` in the profile; print them with `--debates-table` and paste that table, never a retyped one. An option with no stats on file is still listed, marked "not ranked". (Member's rule, 26 Dec 2026.)
5. **No guide data, no claim.** If the guides' picks were not recorded, the report cannot call anything "standard" or "BiS by consensus". Say "our estimate". If a guide could not be opened (Icy Veins returns HTTP 403 to automated fetches; it was read in a member's own browser on 30 Dec 2026), name it as not read and ask the member to paste the page. Do not work around a site's block.
6. **Record how each guide was read**: on the page, or through a summary. A summary can garble an item name; check it before relying on it.

### Step 12. Add how to get it

For every target record: source, boss or NPC, location, drop chance, cost, reputation needed, and the quest chain from its first step.

- Mark a chance **"about"** unless it comes from a large sample. Write "not known" if there isn't one.
- Old Classic drop rates aren't Forever drop rates. Label them if used.
- Prices need the date, region, ruleset and faction.
- Give **one or two stand-ins** for anything rare, slow or expensive.

### Step 13. Make it personal

1. Compare each target with what the player **wears now**. Show the gain.
2. Tick off what they own.
3. Put the steps in order. Start with the biggest gain for the least time and gold.

| Order | Usually |
|---|---|
| 1 | Free fixes: rotation, talents, gear sitting in the bank |
| 2 | Cheap purchases that are final pieces |
| 3 | Currency they already have |
| 4 | Dungeons that cover several needs in one run |
| 5 | Long quest chains and tier upgrades |
| 6 | Reputation and PvP grinds |

Don't enchant stand-ins with expensive enchants. Don't send someone to farm an item that is only a tie.

The checker prints what each missing target is worth **today**, added alone to what the player owns. Use that order for the plan. A slot with nothing on record shows an overstated gain: confirm what is worn first.

### Step 14. Run the checker and audit

```
python scripts/bis_check.py --profile data/bis/<spec>.json --pool local/<member log>.md --build <talents> --weapon "<current weapon>"
python scripts/bis_check.py --profile data/bis/<spec>.json --report <finished report .md, .txt or .pdf>
python scripts/report_build.py --profile data/bis/<spec>.json --template <template.md> --pool local/<member log>.md --out <report.md> --pdf
```

- **Build the report with `scripts/report_build.py`.** The template names each item (`{{stats:Item Name}}`) and the script copies the stat line from the gear file, so nothing is retyped. `{{debates}}` pastes the debates table. One template makes both versions: `--share` drops every `<!--personal-->` block and empties the tick boxes. `--pdf` renders landscape letter with the page number on every page. A PDF built this way is checked through the `.md` beside it.
- `--consider "<item>"` shows what any item on file is worth today over the owned gear. `--ladder "<item>"` (repeatable, in plan order) shows total hit and the gain after each step: use it for the plan and the hit page, never mental arithmetic.

- **Every ERROR is fixed before anything is sent.** Fix the data, not the checker.
- **Every WARN becomes a sentence in the report**: a tie, a close call that depends on the weights, a slot we cannot rank, a home-made build.
- Run it twice: once on the list before layout, once on the finished report. A share copy also gets `--deny <name>` for each personal detail that must not appear.
- Then run section 9 for what a script cannot see.

---

## 7. What changes by role

| Role | What to do differently |
|---|---|
| **Melee damage** | Weapon first. Hit to 8%, Expertise to 6.5%, then weights |
| **Hunters** | Ranged weapon first. Hit to 8%, usually all from gear. The pet uses the Hunter's hit too |
| **Caster damage** | Hit toward 17%, less talents. Then spell damage, crit and haste. In dungeons far less hit is needed |
| **Healers** | No hit. Healing Power first. Guides split on the rest, so give **two profiles**: more healing, and more mana. Ask whether they run dry |
| **Tanks** | No single score works. Make **two lists**: survival (Stamina, armor, Defense, avoidance) and threat (hit, Expertise, damage stats). Say which one each item is for |
| **PvP** | Separate list. Stamina and burst matter more, and players need less hit than bosses |

**Raid BiS** uses the same steps. Add raid drops in step 6, include tier tokens in step 9, and note who else in the raid wants the item.

---

## 8. Report format

Use the same order every time so guild members can compare reports.

### 8.1 Pages

| # | Page | Must include |
|---|---|---|
| 1 | **Target for every slot** | Tick box, slot, item, what it gives, where to get it, cost or chance |
| 2 | **What to do, in order** | Tick box, step, why, details. Then the quest chains with coordinates |
| 3 | **Stand-ins** | Same columns as page 1 |
| 4 | **Enchants** | Slot, enchant, effect, cheaper option |
| 5 | **Tier set** | Pieces to turn in, where they drop, which part uses them, fees |
| 6 | **Which stats matter** | Priority order, what each stat is worth, one or two worked examples |
| 7 | **Best weapons** | Top 6 with source, plus the best one to buy |
| 8 | **Talents** | Every talent, points, and what it does in plain words |
| 9 | **Caps and playstyle** | Hit math for this player, when to change builds, mana or farming notes |
| 9b | **Where the guides disagree** | Every debated slot and the talent build: each option, who lists it, the case for it, which one this report uses, what would settle it. From `--debates-table` |
| 10 | **Raid sheet** (optional) | Rotation, consumables, group setup |

Drop a page that doesn't apply. A healer has no hit page; use a mana page instead.

### 8.2 Rules for the layout

- Landscape letter, readable when printed. Body text 10-11 pt.
- Page 1 must fit on one page.
- Page number, spec and month on every page.
- **Every item shows its slot and full stats.** Mark anything that isn't always on with **Use** or **Chance**.
- Plain words. Explain any term a new player might not know.
- Say which numbers are estimates.
- State the build and hit assumption on page 1 or the stats page.

### 8.3 Two versions

| | Personal | Share copy |
|---|---|---|
| Boxes | Ticked for owned items | All empty |
| Name | Character name | No name |
| Owned off-spec gear, gold, respec notes | Yes | **Remove** |
| Assumptions | Known | Spelled out: faction, talents, hit |

Build both from one template with `scripts/report_build.py` (step 14), so the two copies cannot drift apart.

**Privacy.** This repo is public. Character sheets, gold, plans and finished personal reports go in `local/` or `CLAUDE.local.md` (both git-ignored), never in `knowledge/` or `docs/`. Use only the details a member chose to give. Don't include real names, or put one member's gold or gear in another member's report.

### 8.4 Fill this in first

Build the report from this block, so the facts are checked before the layout starts.

```yaml
character:
  name:
  class:
  spec:
  talents: ""            # exact points, for example 12/34/5
  level: 60
  faction: Horde
  ruleset: US Normal
  role: raid single-target damage
  phase: 1
  checked_on: YYYY-MM-DD
caps:
  hit_cap: 8
  hit_from_talents: 0
  hit_from_gear_now: 0
weights:
  base: attack power
  sources: []            # site, date, talents assumed
  values: {}
slots:
  - slot: Head
    target:
      name:
      stats: ""          # copy the FULL tooltip
      effect_type: always_on   # always_on, use or chance
      source:
      cost_or_chance:
      tooltip_url:
      tooltip_checked: false
      lists_agreeing: 0
      conflicts: ""
    owned: false
    wearing_now:
    stand_ins: []
plan: []                 # step, why, details, gold, status
open_questions: []
```

Keep one filled-in block per character, for example `local/characters/<name>.md` (git-ignored). Update it when gear changes, then rebuild the report from it.

**Where each fact lives, so there is only one copy:**

| Fact | File |
|---|---|
| Item stats, sources, chances (shared game facts, tagged) | the tables in `knowledge/gear/<spec>.md` |
| Weights, caps, builds, set bonuses, guide picks, deviations | `data/bis/<spec>.json` |
| What the member owns and wears | their log in `local/`, in a table whose heading contains "owns" or with `[x]` in a Done column |

The checker reads all three. A report is a view of them; if a report and the gear file disagree, the report is wrong.

---

## 9. Audit checklist

### 9.1 What the checker enforces

`python scripts/bis_check.py --selftest` plants each of these mistakes in a clean list and confirms the checker catches it. Run it after changing the script.

| Code | Catches | Stops |
|---|---|---|
| A1 | An item with no slot, no stats, or stats marked "not recorded" | Ranking an item nobody has read |
| A2 | An item with far fewer stat points than others in its slot | A stat left off at the source (the helm without +38 Int) |
| A3 | Proc or use text with no **Use** or **Chance** label | Effects shown as always on |
| A4 | The same item with different stats in two places | Copies drifting apart; one source dropping a stat |
| A5, A6 | Text that is not a stat; a stat with no weight | Anything being silently ignored |
| A7 | Items resting only on a fan database | Spending gold before checking the in-game tooltip |
| B2 | A better whole set exists in our own pool | Wrong best-in-slot |
| B3 | Hit over the cap, or short of it, for each build. Over the cap is an error until the reason is recorded under `accepted` | Hit counted twice; a build that cannot be reached |
| B4 | The winner changes under another sim's weights | Calling a close call "best" |
| B5 | Weights or item stats older than the last change | Stale numbers |
| B6 | Fewer than three ranked candidates in a slot | A made-up second or third choice |
| B7 | A target that is worth nothing, or a tie, over what is owned | Farming or buying for no gain |
| B8 | The targets change at another build the profile lists | One list printed for two builds |
| C0 | No guide picks recorded; Icy Veins or Wowhead not read | Calling something standard without checking |
| C1 | A home-made build without its reasons; a "standard" build with no guide named | Unexplained theorycraft |
| C2 | A target none of the guides pick, with no reason recorded | Drifting from the accepted list |
| C3 | A target only a minority of the guides pick | Presenting one guide's choice as the consensus |
| C4 | A debated slot or build with no written case for every option | One side of a debate shown as the answer |
| D1 to D6 | Report rows against the pool: unknown item, missing stat, missing slot, missing label, two versions of one item, a target that differs from the gear file | Stats left off reports; pages that disagree |
| D7 | A personal detail in a share copy | Privacy slips |
| D8 | A report that does not name every option of a debated slot or build | The other side left off the page |

**What it cannot check:** whether the tooltip in the gear file is itself right (only a second source or the in-game tooltip can), weapons, trinkets and procs (they need a sim), the value of talent points, and whether the weights are right. Its scores are estimates.

### 9.2 By hand

**Items**

- [ ] Every tooltip was opened, not copied from a guide table
- [ ] No Int, Sta, hit or Expertise is missing
- [ ] Stats are from the current patch, not before the Dec 14 item changes
- [ ] The class can equip it and the faction can get it
- [ ] Use and chance effects are labeled

**Math**

- [ ] Weights are newer than the last change to the spec
- [ ] At least two sims were compared
- [ ] Hit was added up for the whole set, talents included
- [ ] Hit past the cap was counted as 0
- [ ] Set bonuses were counted for the whole set

**Player**

- [ ] Compared with what they wear **now**
- [ ] Bank and off-spec gear checked
- [ ] Every "farm this" step is a real gain, not a tie

**Report**

- [ ] `scripts/bis_check.py` shows 0 errors on the list and on the finished report
- [ ] Every checker warning has a sentence in the report
- [ ] The talent build is labelled "published by ..." or "our own variation of ...", with the points that moved
- [ ] Every slot that differs from Icy Veins, Wowhead and the other guides shows the standard pick, ours, and the reason
- [ ] Every debated slot and the talent build list all options with a case for each and what would settle it
- [ ] No second or third choice is printed for a slot the pool cannot rank
- [ ] The pages agree with each other: page 1, the plan and the stand-ins
- [ ] Disagreements between sources are stated
- [ ] Prices and chances have dates or "about"
- [ ] The share copy has no personal details
- [ ] Every page was looked at after building

If something was wrong in an earlier version, say what changed and why.

---

## 10. Mistakes this method is built to prevent

| What happened | Rule |
|---|---|
| Black Dragonscale Helm was listed without +38 Int, so the wrong helm became the target | Step 7: full tooltip |
| Several Tier 0.5 pieces were also missing Int, making them look worse than old bracers | Step 7 |
| Boots were chosen without counting total hit | Steps 8 and 9 |
| The 6-piece bonus was missed when the helm changed | Step 9 |
| The first weights came from one sim and overrated Int | Step 5: two sims |
| A Hammer was the first step in the plan, though the player's own weapon was nearly as good | Step 13 |
| A new helm was compared with an old one he no longer wore | Section 3: current gear |
| Farming advice about skipping Flame Shock could have been used in raids | Always say which content the advice is for |
| Targets changed between reports with no explanation | Section 9, last line |
| The target table held four hit pieces: 9% hit at 12/34/5. In the finished set the second hit ring is a tie with a ring already owned, and no report said so (drill 03) | Step 9 for every build; checker B2, B3, B7 |
| During drill 03 the second ring was changed to the higher-scoring one, then changed back the same day when the guides were read: all three list the original ring and the gap is a tie | Step 11 before step 9's result is acted on; checker `accepted` |
| The plan said "go 17/34/0 once gear gives 8% hit", but the pre-raid pool tops out at 7% (drill 03) | Step 9; checker B3 |
| Second and third choices were given for slots where only the winner had stats on file (drill 03) | Step 6; checker B6 |
| Stats with no weight were deleted so the score function would run, then never came back (drill 03) | Step 8; checker A6, D2 |
| One item was typed in several places and the copies drifted (drill 03) | One copy of every item; checker A4, D5 |
| 12/34/5 was used as "the raid build" without saying it is an unsimmed variation of the published 17/34/0 and 17/33/1 (26 Dec 2026) | Step 11; checker C1 |
| No guide's pick was recorded per slot, so nothing could be shown to be standard (drill 03) | Steps 6 and 11; checker C0, C2 |

---

## 11. Example requests

- "Make a pre-raid report for my Hunter. Here's my talent screenshot and gear."
- "Is this ring an upgrade for me?" Use steps 7, 8 and 9, then run the checker with the member's log as `--pool` and `--consider "<item>"`: the "worth today" list answers it.
- "Make a share copy for a guild Fury Warrior, no character details."
- "The new patch is out. Which of our reports are out of date?" Use step 2 on each file.
- "Compare raid BiS and pre-raid BiS for my Shaman."

## 12. Model note for the agent

- **Claude Sonnet 5.6:** collecting tooltips, prices and drop chances, and building the PDF from a checked data block.
- **Claude Opus 5.6:** reading talents, choosing weights, settling conflicts and the final audit.
