# WoW Forever — Enhancement Shaman at level 60 (pre-raid and Phase 1)

Data as of: 2026-12-26 b:1.60.1.71619
Provenance: [T5 fan-itemdb 2026-12-26 b:1.60.1.71619] for item stats, drop chances and prices unless a line carries its own tag. Sims and guide picks are tier 5 estimates, not confirmed facts. Verify an item against a member's own tooltip (tier 2) before spending a lot of gold on it.
Source: Item databases, sims and guides listed in `sources.md`, read 24-26 Dec 2026. Method: `docs/bis-method.md`.

Default assumptions: Horde, single raid boss, two-hand weapon, 12/34/5 talents. **12/34/5 is a low-hit variation of the published 17/34/0 and 17/33/1 and has not been simmed** (see Talents). **At the published builds almost every point of hit must come from gear, so the head, neck, legs and boots change, and pre-raid gear tops out at 7% hit** (see Whole-set check).
Machine-readable profile for `scripts/bis_check.py`: `data/bis/shaman-enhancement-60.json`. Change a weight, cap or build there and here together.

## How the spec decides the gear
- Mental Dexterity turns Intellect into Attack Power and Mental Quickness turns it into spell damage, so Intellect is a real damage stat (`knowledge/talents-shaman.md`).
- Tidal Focus 5/5 gives 5% hit, leaving 3% to find on gear for raid bosses.
- Maelstrom Weapon 5/5 adds 9% spell hit [T1 blizz-hotfix 2026-12-07], so 8% hit from gear and talents also brings spells to the 17% spell cap.
- Stormstrike and Windfury reward slow two-handers, about 3.3 to 3.8 speed.
- Blizzard's stated intent is that Strength is always the strongest stat [T1 blizz-forum 2026-11-06]. Sims since the 10 Nov hotfix put Strength and Intellect about level [T5 sim-wowsims 2026-12-26; T5 sim-sixtysim 2026-12-25; T5 sim-mythicsim 2026-12-26].

## Stat weights (Attack Power = 1)
| Stat | wowsims | SixtySim | wowhandbook |
|---|---|---|---|
| 1% hit, up to 8% | 77 | - | 66 |
| 1% Expertise, up to 6.5% | 50.2 | - | - |
| 1% crit (14 rating) | 40.7 | 2.91 per rating | 43 |
| 1% haste | 25.2 | 2.89 per rating | - |
| Strength | 2.2 | 2.20 | 2.2 |
| Intellect | 2.2 | 2.31 | 2.25 |
| Agility | - | 1.55 | 1.7 |
| Spell damage | - | 1.40 | 1.6 |

1 Attack Power is roughly 0.2 DPS. Hit past 8% is worth nothing to a two-hander's melee swings.

## Pre-raid targets
| Slot | Item | Stats | Where |
|---|---|---|---|
| Weapon | The Unstoppable Force (2H mace) | 56.5 DPS, 3.60 speed, +18 Str, +17 Sta, 2% crit. Chance: 1 sec stun | Frostwolf Clan Exalted, 156g 49s |
| Head | Black Dragonscale Helm | +38 Int, +21 Agi, 1% crit | Leatherworking, BoE, about 100g |
| Neck | Mark of Fordring | +26 AP, 1% crit | Quest: In Dreams |
| Shoulders | Spaulders of The Five Thunders | +10 Str, +11 Int, +11 Sta, +8 spell damage, 1% Expertise | Tier 0.5 part 3 |
| Back | Arcanoweave Cloak | +8 Int, +16 spell damage, 1% hit | 75 Reals |
| Chest | Chain of The Five Thunders | +16 Str, +17 Int, +17 Sta, +18 spell damage, 1% crit | Tier 0.5 part 4 |
| Wrist | Bands of The Five Thunders | +9 Str, +9 Int, +10 Sta, +9 spell damage | Tier 0.5 part 1 |
| Hands | Fists of The Five Thunders | +9 Str, +10 Int, +10 Sta, +9 spell damage, 1% crit | Tier 0.5 part 2 |
| Waist | Girdle of The Five Thunders | +10 Str, +11 Int, +11 Sta, +8 spell damage, 1% hit | Tier 0.5 part 2 |
| Legs | Ironfeather Leggings | +18 Int, +38 spell damage, 1% crit | Leatherworking, BoE, about 50g |
| Feet | Treads of The Five Thunders | +12 Str, +12 Int, +13 Sta, +13 spell damage, 4 mp5 | Tier 0.5 part 3 |
| Ring | Don Julio's Band | +14 AP, +10 Sta, 1% hit, 1% crit | Frostwolf Clan Exalted, 75g 56s |
| Ring | Channeler's Ring | +14 Int, +9 spell damage, 1% hit | 75 Reals |
| Trinket | Blackhand's Breadth | 1% crit. Use: +5% crit on one target for 20 sec, 5 min cooldown | Quest: For The Horde! |
| Trinket | Heart of Wyrmthalak | +13 Fire Resistance. Chance: 112-168 Fire damage, triple against Orcs | Overlord Wyrmthalak, about 15% |
| Relic | Totem of the Maelstrom | Lightning Bolt can also trigger Maelstrom Weapon, at half the chance | 50 Reals |

- Shoulders, chest, wrist, hands, waist and feet make six Five Thunders pieces, which completes the set bonuses, including +23 spell damage at 6 pieces. The smaller bonuses are not recorded here. The Face is not needed.
- Reals are Tarnished Undermine Reals, spent at Pix Xizzix in Booty Bay: one per level 55+ dungeon boss per day, hold up to 250.

## Whole-set check (26 Dec 2026, wargame drill 03)
Worked out by `scripts/bis_check.py` from the tables in this file and the default weights. Scores are estimates [T5 sim-wowsims 2026-12-26]; 1 EP is about 0.2 DPS.

- **The target table is the published pre-raid list** (see Published guides below). It was built for 17/34/0 and 17/33/1, where talents give 0 or 1% hit.
- **12/34/5: the targets total 9% hit, 1% over the cap.** Tidal Focus 5%, Arcanoweave Cloak 1%, Girdle 1%, Don Julio's Band 1%, Channeler's Ring 1%. Once all four are worn, Channeler's Ring scores 44.3 against Painweaver Band's 52.7, under all three weight sets. The gap is 8.4 EP, about 1.7 DPS: a tie. The published ring stays as the target because the gap is a tie, it is a full upgrade until the other three hit pieces are worn, and it is needed at the published builds. Do not farm or buy one to replace the other.
- **17/34/0: 8% hit is not reachable before raids.** The targets give 4%. The best set in this file's pool gives 7%: Face of The Five Thunders, Nacreous Shell Necklace, Blademaster Leggings and Windreaver Greaves replace the helm, Mark of Fordring, Ironfeather Leggings and Treads. Wowhead's guide says the same: Horde sits at 7% [T5 fan-wowheadguide 2026-12-16]. Blackmaw Chopper's 1.5% hit (a Barrow Deeps drop) brings it to 8.5%.
- **17/33/1: the same best set reaches exactly 8%** with the one Tidal Focus point.
- At 17/34/0 and 17/33/1 the legs are a tie (Blademaster Leggings by 4.4 EP; Ironfeather Leggings win under wowhandbook's weights) and the helm is close (Face by 10.9 EP, because it keeps the 6-piece bonus when Windreaver Greaves replace Treads).
- **Second and third choices:** only the ring slot has more than two items with stats here. For every other slot this file supports a first choice and at most one runner-up. Bloodmail Boots, Pristine Scorpid Leggings, Totem of Rage, Cord of The Five Thunders, Gnomish Battle Chicken and the Five Thunders legs are named by guides or sims but have no stats recorded, so they are not ranked.

## Published guides (read 26 Dec 2026)
What the guides list, so every target can be compared with the accepted standard. Machine-readable copy: `data/bis/shaman-enhancement-60.json`.

- **Icy Veins was not read.** Every page returned HTTP 403 on 26 Dec 2026. Nothing here is checked against it.
- **Wowhead** (Yebb, updated 16 Dec, read on the page) [T5 fan-wowheadguide 2026-12-16]: raid build 17/33/1. Pre-raid: Black Dragonscale Helm, Nacreous Shell Necklace, Spaulders, Arcanoweave Cloak, Chain, Bands, Gauntlets of The Five Thunders, Girdle, Ironfeather Leggings, Treads, Channeler's Ring, Don Julio's Band, Heart of Wyrmthalak, Blackhand's Breadth, The Unstoppable Force, Totem of the Maelstrom. Its author says to move points into Tidal Focus below 8% hit.
- **Method** (Finduz, updated 3 Dec, before the 7 and 15 Dec class changes, read on the page) [T5 fan-method 2026-12-03]: raid build 17/34/0, or 11/32/8 for extra hit and mana. Pre-raid differs from Wowhead at: Face of The Five Thunders, Mark of Fordring, Fists of The Five Thunders, Pristine Scorpid Leggings, Bloodmail Boots, Hand of Justice (second trinket), Totem of Rage.
- **classicwowforever.com** (updated 24 Dec, marked Beta, simmed on a Dwarf; read through a page summary, item names not checked on the page) [T5 fan-cwfbis 2026-12-24]: raid build 17/33/1. Pre-raid differs from Wowhead at: Face of The Five Thunders (Black Dragonscale Helm 0.9 DPS behind), Mark of Fordring, Pauldrons of The Five Thunders, Fists of The Five Thunders, Bloodmail Boots (Windreaver Greaves 0.8 DPS behind), Totem of Rage (its own sim puts Totem of the Maelstrom 5.7 DPS higher).
- **Timesaver** (21 Dec, page summary) [T5 fan-timesaver 2026-12-21]: raid build 17/34/0, or 17/26/8 with Tidal Focus 5/5 while hit is low. Its gear list is an Alliance stat-score list with no Tier 0.5 pieces, so it is not compared slot by slot.
- **RankedBoost** (19 Dec, page summary, lowest confidence) [T5 fan-rankedboost 2026-12-19]: reported to show 12/34/5 as its build. Not verified on the page.

**How this file's targets compare.** All sixteen targets are the pick of at least one of Wowhead, Method and classicwowforever.com. Eight are the same in all three (back, chest, wrist, waist, both rings, weapon, Heart of Wyrmthalak). The other eight are debated.

### Where there is a debate: every option and the case for it
Rule (26 Dec 2026): when the guides disagree, or our own check disagrees with them, list every option with the case for each, and say what would settle it. "This list" marks the option in the target table above. Copied from the profile with `python scripts/bis_check.py --profile data/bis/shaman-enhancement-60.json --debates-table`; change it there, not here. Guide picks are [T5 fan-wowheadguide 2026-12-16; T5 fan-method 2026-12-03; T5 fan-cwfbis 2026-12-24]; EP figures are estimates [T5 sim-wowsims 2026-12-26]. Icy Veins was not read.

| Slot | Option | Listed by | The case for it |
|---|---|---|---|
| Talent build | 17/34/0 | — | Published by Method and Timesaver. Keeps Improved Stormstrike 2/2 and all 17 Elemental points. Every point of hit has to come from gear, and pre-raid gear tops out at 7%. |
| Talent build | 17/33/1 | — | Published by Wowhead and classicwowforever.com. One Improved Stormstrike point moves to Tidal Focus for 1% hit, and the best pre-raid set then reaches exactly 8%. That set swaps in Nacreous Shell Necklace, Blademaster Leggings and Windreaver Greaves, with the Face to keep the set bonus. |
| Talent build | 12/34/5 (this list) | — | Not any guide's raid build. Tidal Focus 5/5 gives 5% hit, so three hit pieces reach 8% and the helm, neck, legs and boots can be the higher-scoring non-hit ones. Gives up Reverberation 3 and Trial by Fire 2. Not simmed. |
| Talent build | *What settles it* | | A sim of the three builds on the member's own gear, or gear that gives 8% hit without talents |
| Head | Black Dragonscale Helm (this list) | Wowhead | Wowhead's pick. +38 Int, +21 Agi, 1% crit scores 157.9 against the Face's 134.3. With six Five Thunders pieces already worn elsewhere it is 23.6 EP ahead at 12/34/5. |
| Head | Face of The Five Thunders | Method, classicwowforever.com | Method's and classicwowforever.com's pick; 0.9 DPS ahead in classicwowforever.com's sim. It counts as a set piece, so it keeps the six-piece bonus when the boots are not Treads. Ahead by 10.9 EP at 17/34/0 and 17/33/1 in our check. |
| Head | *What settles it* | | Which boots are worn: with Treads the helm, with non-set boots the Face |
| Neck | Mark of Fordring (this list) | Method, classicwowforever.com | Method's and classicwowforever.com's pick. +26 AP and 1% crit, 66.7 EP. Ahead by 35.6 EP at 12/34/5, where the necklace's hit would be over the cap. |
| Neck | Nacreous Shell Necklace | Wowhead | Wowhead's pick. Its 1% hit makes it 108.1 EP while hit is short: ahead by 41.4 EP at 17/34/0 and 17/33/1. |
| Neck | *What settles it* | | Total hit: at 8% without the neck, Mark; below that, Nacreous |
| Shoulders | Spaulders of The Five Thunders (this list) | Wowhead, Method | Wowhead's and Method's pick. Stats on file, 108.4 EP with 1% Expertise. |
| Shoulders | Pauldrons of The Five Thunders | classicwowforever.com | classicwowforever.com's pick, 1.8 DPS ahead of the Spaulders in its sim: a tie. No stats on file here, and the name came through a page summary, so it is not ranked. |
| Shoulders | *What settles it* | | The Pauldrons of The Five Thunders tooltip, and a check of the name on the page |
| Hands | Fists of The Five Thunders (this list) | Method, classicwowforever.com | Method's and classicwowforever.com's pick. Stats on file, 96.0 EP with 1% crit. |
| Hands | Gauntlets of The Five Thunders | Wowhead | Wowhead's pick, read on the page. classicwowforever.com lists it as a separate item below the Fists. No stats on file here, so it is not ranked. |
| Hands | *What settles it* | | The Gauntlets of The Five Thunders tooltip |
| Legs | Ironfeather Leggings (this list) | Wowhead, classicwowforever.com | Wowhead's and classicwowforever.com's pick. +18 Int, +38 spell damage, 1% crit, 137.3 EP; a crafted item that can be bought. |
| Legs | Pristine Scorpid Leggings | Method | Method's pick, and Timesaver's, which rates Ironfeather at 92% of it. Method's page predates the 7 and 15 Dec class changes. No stats on file here, so it is not ranked. |
| Legs | *What settles it* | | The Pristine Scorpid Leggings tooltip |
| Feet | Treads of The Five Thunders (this list) | Wowhead | Wowhead's pick. The sixth Five Thunders piece (+23 spell damage at six) and 72.3 EP on its own. Best at 12/34/5, where boots with hit add nothing. |
| Feet | Bloodmail Boots | Method, classicwowforever.com | Method's and classicwowforever.com's pick, and also Timesaver's and RankedBoost's. SixtySim has them about 12 DPS ahead in a build with less Tidal Focus. No stats on file here, so it is not ranked. |
| Feet | *What settles it* | | The Bloodmail Boots tooltip, then the whole-set check at the member's build |
| Ring | Channeler's Ring (this list) | — | With Don Julio's Band, the pick of all three guides. 121.3 EP while its 1% hit is usable, which is every case except a finished 12/34/5 set. |
| Ring | Painweaver Band | — | No guide's first pick; Method lists it as the cheaper option. In a finished 12/34/5 set the fourth point of hit is over the cap and it scores 52.7 against 44.3: 8.4 EP ahead, a tie. |
| Ring | *What settles it* | | Whether Cloak, Girdle and Don Julio's Band are all worn at 12/34/5 |
| Trinket | Blackhand's Breadth (this list) | Wowhead, classicwowforever.com | Wowhead's and classicwowforever.com's pick beside Heart of Wyrmthalak. 1% crit always on, plus a Use effect; a quest reward. |
| Trinket | Hand of Justice | Method | Method's pick beside Heart of Wyrmthalak. classicwowforever.com's sim has it 2.8 DPS behind Heart of Wyrmthalak. No stats on file here, so it is not ranked. |
| Trinket | *What settles it* | | A sim that compares the two; trinkets are not scored with weights |
| Relic | Totem of the Maelstrom (this list) | Wowhead | Wowhead's pick. classicwowforever.com's own sim puts it 5.7 DPS above the totem that site lists. |
| Relic | Totem of Rage | Method, classicwowforever.com | Method's and classicwowforever.com's pick. Method's page predates the 7 and 15 Dec class changes. No stats on file here, so it is not ranked. |
| Relic | *What settles it* | | A sim on the current build |

**Where sims disagree** [T5 sim-sixtysim 2026-12-25]
- Neck: Nacreous Shell Necklace wins below 8% hit, Mark of Fordring at 8%.
- Feet: Bloodmail Boots beat Treads by about 12 DPS in a build with less Tidal Focus. Wowhead and ConquestCapped pick Treads.
- Waist and first trinket: Cord of The Five Thunders and Gnomish Battle Chicken are each ahead by under 1%.

## Stand-ins
| Slot | Item | Stats | Where |
|---|---|---|---|
| Weapon | Taran Icebreaker (2H mace) | 49.7 DPS, 3.80 speed, +14 Sta. Chance: Fire damage | Blackrock Depths trash, or Auction House about 95g |
| Head | Face of The Five Thunders | +16 Str, +17 Int, +17 Sta, +14 spell damage, 1% crit, 2 mp5 | Tier 0.5 part 4 |
| Neck | Nacreous Shell Necklace | +8 Int, +7 Sta, +9 spell damage, 1% hit | Cannon Master Willey, about 18% |
| Legs | Blademaster Leggings | +24 AP, 1% hit, 1% crit, 2% dodge | The Beast, about 19% |
| Feet | Windreaver Greaves | +20 Agi, +4 Int, 1% hit | Kirtonos the Herald, about 18% |
| Ring | Painweaver Band | +12 AP, +9 Sta, 1% crit | General Drakkisath, about 23%. Equal to Channeler's Ring at 12/34/5 once Cloak, Girdle and Don Julio's Band are worn (see Whole-set check) |
| Ring | Blackstone Ring | +20 AP, +6 Sta, 1% hit | Princess Theradras, about 43% |
| Ring | Signet of Ferocity | +20 AP, +10 Sta, 1% hit | The Watchers, Friendly, 8 Enchanted Thorium Bars |
| Relic | Totem of Rage | Shocks deal 2% more damage | Magmus, about 18% |

## Best weapons overall
| # | Weapon | Stats | Where |
|---|---|---|---|
| 1 | Wyr'raendor, the Rotcleaver (axe) | 67.0 DPS, 3.70 speed, +29 Str, +24 Sta. Chance: 105-147 Nature damage [T2 wowhead-forever 2026-12-26] | Ancient of Decay, Hyjal Summit, about 11% |
| 2 | Abysswalker Greathammer (mace) | 67.1 DPS, 3.60 speed, +27 Str, +25 Sta. Chance: 151-185 Holy damage [T2 wowhead-forever 2026-12-26] | Gharalis the Abyssal, Hyjal Summit, about 14% |
| 3 | Worldspine Maul (mace) | 67.0 DPS, 3.50 speed, +22 Str, +32 Sta, 1% crit, +20 spell damage | The Wild King, Hyjal Summit, about 14% |
| 4 | Premier High Warlord's Destroyer (mace) | 64.6 DPS, 3.80 speed, +14 Str, +26 Sta, +21 Int, +25 spell damage [T2 wowhead-forever 2026-12-26] | PvP Rank 14, 22,500 Honor and 20 Alterac Valley Marks |
| 5 | Blackmaw Chopper (axe) | 67.1 DPS, 3.30 speed, +32 Agi, +23 Sta, +15 Int, 1.5% hit [T2 wowhead-forever 2026-12-26] | Elder Tangleclaw, Barrow Deeps, about 13% |
| 6 | The Unstoppable Force (mace) | See above | Frostwolf Clan Exalted |

- Number 1 is agreed. Sims swap 2 and 3. No sim found compares 4 and 5 directly.
- MythicSim puts number 6 about 3% behind number 1, and Taran Icebreaker under 1% behind number 6 before raids [T5 sim-mythicsim 2026-12-25].
- Best BoE: Forest Defender's Axe, 61.5 DPS, 3.30 speed, +18 Str, +27 Sta, +28 spell damage, about 470g on US Normal Horde on 26 Dec.

## Talents
- **12/34/5** (a low-hit variation, not the guides' raid build) while gear gives less than 8% hit: Concussion 5, Elemental Devastation 3, Call of Flame 3, Elemental Focus 1; Thundering Strikes 5, Ancestral Knowledge 3, Mental Dexterity 3, Elemental Weapons 3, Shamanistic Focus 1, Flurry 5, Stormstrike 1, Improved Ghost Wolf 2, Spirit Weapons 1, Mental Quickness 2, Improved Stormstrike 2, Maelstrom Weapon 5, Rage of the Farseer 1; Tidal Focus 5. **What changed from the published 17/34/0:** 5 Elemental points (Reverberation 3, Trial by Fire 2) moved to Tidal Focus 5 in Restoration. **How far from the guides:** the direction is published, the exact split is not confirmed. Wowhead's author says to move points into Tidal Focus below 8% hit; Method lists 11/32/8 and Timesaver 17/26/8 with Tidal Focus 5/5 for low hit; RankedBoost is reported to show 12/34/5 itself, unverified (see Published guides). **Why:** Tidal Focus gives 5% hit, worth about 385 EP at 77 per 1% while the player is below the cap, and pre-raid gear alone cannot reach 8%. **What it gives up:** shorter Shock cooldowns and stronger Fire Nova and Magma Totem; no sim in this file prices that. **Go back to 17/34/0 when** gear alone gives 8% hit or a sim shows the Elemental points are worth more. It has not been simmed.
- **17/34/0** once gear alone gives 8% hit, which needs a raid weapon with hit (see Whole-set check): the Tidal Focus points become Reverberation 3 and Trial by Fire 2. Method and Timesaver list 17/34/0; Wowhead and classicwowforever.com list 17/33/1, the same build with one Improved Stormstrike point moved to Tidal Focus (see Published guides). Icy Veins was not read.
- **8/32/11** if mana runs out in boss fights: keeps Water Shield, Mindfulness 3 and Totemic Focus 2, and drops Improved Ghost Wolf and most of the Elemental points.

## Raid rotation
1. Before the pull: Windfury Weapon, Lightning Shield, then Strength of Earth, Magma, Mana Spring and Windfury totems.
2. Magma Totem and Flame Shock stay up. Rage of the Farseer on the pull and on cooldown.
3. Stormstrike, then Lightning Bolt at exactly 5 Maelstrom Weapon stacks, then Earth Shock, then Fire Nova.
4. Never cast Lightning Bolt below 5 stacks; it resets the swing timer.

What each button adds [T5 sim-sixtysim 2026-12-26]: Stormstrike 126 DPS, Earth Shock 106, Lightning Bolt 63, Fire Nova 52, Magma Totem 32, Flame Shock 29. When farming single mobs, skip totems and Flame Shock to save mana.

## Consumables
Sim gains [T5 sim-sixtysim 2026-12-25]: Flask of Supreme Power 50 DPS, Juju Power 16, Major Mana Potion 15, Elemental Sharpening Stone 12, Greater Arcane Elixir 12, Smoked Desert Dumplings 10, Juju Might 9.5, Demonic Rune 8. Sharpening stones work alongside Windfury Weapon. World buffs do nothing inside raids. Exact stacking rules are not confirmed.

## Two Shamans in a 10-player raid
- Windfury, Grace of Air, Strength of Earth and Flametongue Totems are raid-wide, and Grace of Air stacks with Windfury [T1 blizz-forum 2026-10-16].
- Mana Spring, Mana Tide, Healing Stream, Tremor and Stoneskin reach only the Shaman's own group. Two of the same totem do not stack [T5 fan-conquestcapped 2026-12-26].
- Put one Shaman in each group. The Enhancement Shaman drops Windfury and Strength of Earth; the other drops Grace of Air.

## Enchants
Crusader (weapon), Superior Strength (hands +15, wrist +9), Greater Stats (chest), Greater Agility +7 (feet), Agility +5 (back), Strength +5 (neck), Arcanum of Rapidity 1% haste or Lesser Arcanum of Voracity +8 Str (head and legs). Guides disagree on the weapon: some prefer Revelation or Spellblasting.

## Tier 0.5: The Five Thunders
Starts with Mokvar, Orgrimmar (35.0, 38.3). Parts go in order. The Enhancement version of each piece has Strength on it.

| Elements piece | Drops from | Part | Chance |
|---|---|---|---|
| Bindings (wrist) | Stratholme trash, or Auction House | 1 | Not known |
| Gauntlets (hands) | Pyroguard Emberseer | 2 | About 19% |
| Cord (waist) | Blackrock Spire trash, or Auction House | 2 | Not known |
| Pauldrons (shoulders) | Gyth | 3 | About 20% |
| Boots (feet) | Highlord Omokk | 3 | About 17% |
| Kilt (legs) | Baron Rivendare | 3 | About 10% |
| Coif (head) | Darkmaster Gandling | 4 | About 9% |
| Vest (chest) | General Drakkisath | 4 | About 9% |

- Fees: 20g for part 1, 80g for part 2, 120g for part 4, plus materials.
- Part 4 needs Argent Dawn Honored for the Hallowed Brazier: 120g at the Bulwark, 135g at Light's Hope.

## Quest rewards
- **Mark of Fordring:** Tirion Fordring, Eastern Plaguelands (5.2, 35.6): Demon Dogs, Blood Tinged Skies, Carrion Grubbage, Redemption, Of Forgotten Memories, Of Lost Honor, Of Love and Family (Stratholme, group). Then Myranda the Hag, Western Plaguelands (50.8, 77.8): Scarlet Subterfuge. Then In Dreams from Taelan Fordring, Hearthglen (42.0, 14.8). Only one reward can be chosen; Fordring's Seal is the healing ring.
- **Blackhand's Breadth:** Warlord Goretooth, Kargath (5.8, 47.5): Blood and Thunder, then Warlord's Command. In Lower Blackrock Spire kill Omokk, Voone and Wyrmthalak and find the Important Blackrock Documents. Then Eitrigg's Wisdom, then For The Horde! from Thrall (31.7, 37.8). Kill Warchief Rend Blackhand.

## Staff-post notes that touch this file (added 26 Dec 2026)
- Taran Icebreaker was behaving as a one-handed mace and now behaves as the two-handed mace it is (13 Nov hotfix) [T1 blizz-forum 2026-11-14].
- Most raid drops were improved on 14 Dec [T1 blizz-forum 2026-12-15]. The raid item stats in this file were fetched on 25 and 26 Dec, after that change; anything copied from an older source is not.
- Rage of the Storm, the Shaman quest reward, now has 16 Strength (was 16 Intellect) and 3.6 speed (was 3.2) [T1 blizz-forum 2026-11-11]. Its damage is not in the knowledge base.
- Consumables: 30-minute stat Elixirs now last 1 hour and Flask of Supreme Power needs 20 Dreamfoil and 6 Mountain Silversage [T1 blizz-forum 2026-12-12]; herb nodes give twice as many herbs [T1 blizz-forum 2026-12-18]. World buffs still drop when you enter a raid [T1 blizz-forum 2026-11-24]. Details: `systems-legacy-servers-dates.md` and `mechanics.md`.
- Barrow Deeps was made much easier between 10 and 16 Dec; Elder Tangleclaw, who drops Blackmaw Chopper, lost 20% and then 10% of his health [T1 blizz-forum 2026-12-11] [T1 blizz-forum 2026-12-17].
- Every Enhancement talent number used in this file matches the client build of 22 Dec [T2 wago 2026-12-26 b:1.60.1.71619] (`talents-shaman.md`).
