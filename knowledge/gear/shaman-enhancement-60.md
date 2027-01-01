# WoW Forever — Enhancement Shaman at level 60 (pre-raid and Phase 1)

Data as of: 2027-01-01 b:1.60.1.71619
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
| Legs | Ironfeather Leggings | +18 Int, +38 spell damage, 1% crit | Leatherworking, BoE, about 50 to 80g |
| Feet | Treads of The Five Thunders | +12 Str, +12 Int, +13 Sta, +13 spell damage, 4 mp5 | Tier 0.5 part 3 |
| Ring | Don Julio's Band | +14 AP, +10 Sta, 1% hit, 1% crit | Frostwolf Clan Exalted, 75g 56s |
| Ring | Channeler's Ring | +14 Int, +9 spell damage, 1% hit | 75 Reals |
| Trinket | Blackhand's Breadth | 1% crit. Use: +5% crit on one target for 20 sec, doubled against Orcs and Ogres, 5 min cooldown | Quest: For The Horde! |
| Trinket | Heart of Wyrmthalak | +13 Fire Resistance. Chance: 112-168 Fire damage, triple against Orcs | Overlord Wyrmthalak, about 15% |
| Relic | Totem of the Maelstrom | Lightning Bolt can also trigger Maelstrom Weapon, at half the chance | 50 Reals |

- Shoulders, chest, wrist, hands, waist and feet make six Five Thunders pieces, which completes the set bonuses, including +23 spell damage at 6 pieces. The smaller bonuses are listed under Tier 0.5. The Face is not needed.
- Blackhand's Breadth and Heart of Wyrmthalak match a member's in-game tooltips, which also show that the Breadth's Use effect is doubled against Orcs and Ogres [T2 in-game 2026-12-26].
- Bands, Fists and Girdle match a member's worn pieces on Blizzard's armory page, including the Fists' 1% crit (14 rating) and the Girdle's 1% hit (10 rating) [T2 in-game 2026-12-30]. Spaulders, Treads and Chain are still from fan databases only.
- Auction House prices move. Ironfeather Leggings were listed at about 50g when this file was first written (24 to 26 Dec); a member paid about 80g on 26 Dec on US Normal, Horde [T2 in-game 2026-12-26]. A Forceful Rugged Armor Kit cost 5g 92s the same day [T2 in-game 2026-12-26].
- Reals are Tarnished Undermine Reals, spent at Pix Xizzix in Booty Bay: one per level 55+ dungeon boss per day, hold up to 250.

## Whole-set check (26 Dec 2026, wargame drill 03)
Worked out by `scripts/bis_check.py` from the tables in this file and the default weights. Scores are estimates [T5 sim-wowsims 2026-12-26]; 1 EP is about 0.2 DPS.

- **The target table is the published pre-raid list** (see Published guides below). It was built for 17/34/0 and 17/33/1, where talents give 0 or 1% hit.
- **12/34/5: the targets total 9% hit, 1% over the cap.** Tidal Focus 5%, Arcanoweave Cloak 1%, Girdle 1%, Don Julio's Band 1%, Channeler's Ring 1%. Once all four are worn, Channeler's Ring scores 44.3 against Painweaver Band's 52.7, under all three weight sets. The gap is 8.4 EP, about 1.7 DPS: a tie. The published ring stays as the target because the gap is a tie, it is a full upgrade until the other three hit pieces are worn, and it is needed at the published builds. Do not farm or buy one to replace the other.
- **17/34/0: 8% hit is not reachable before raids.** The targets give 4%. The best set in this file's pool gives 7%: Face of The Five Thunders, Nacreous Shell Necklace, Blademaster Leggings and Bloodmail Boots replace the helm, Mark of Fordring, Ironfeather Leggings and Treads. Wowhead's guide says the same: Horde sits at 7% [T5 fan-wowheadguide 2026-12-16]. Blackmaw Chopper's 1.5% hit (a Barrow Deeps drop) brings it to 8.5%.
- **17/33/1: the same best set reaches exactly 8%** with the one Tidal Focus point.
- At 17/34/0 and 17/33/1 the legs are a tie (Blademaster Leggings by 4.4 EP; Ironfeather Leggings win under wowhandbook's weights) and the helm is close (Face by 10.9 EP, because it keeps the 6-piece bonus when other boots replace Treads). **Bloodmail Boots are the best boots at these builds:** 13.8 EP ahead of Windreaver Greaves and 59.3 ahead of Treads. **In a finished 12/34/5 set they are 52.2 EP behind Treads**, because their hit is over the cap and the six-piece bonus is lost. While a 12/34/5 player is still short of 8% hit they are worth 131.6 EP, more than Treads.
- **Checked against the client's item table** [T2 wago 2026-12-26 b:1.60.1.71619]: Black Dragonscale Helm, Ironfeather Leggings, Channeler's Ring, Don Julio's Band and The Unstoppable Force match this file's stats exactly, and Totem of the Maelstrom's reduced chance is 50%. 10 hit rating is 1% hit and 14 crit rating is 1% crit on these items.
- **Second and third choices:** head, legs, feet and rings have three or more items with stats here, so a second and third choice can be printed for them. Chest, shoulders, wrist, hands, waist and neck have two; back has one. Gnomish Battle Chicken has no stats recorded. Trinkets and relics are not scored with weights, so Hand of Justice and Totem of Rage are listed with their effects and not ranked.

## Published guides (read 26 Dec 2026; Icy Veins 30 Dec 2026)
What the guides list, so every target can be compared with the accepted standard. Machine-readable copy: `data/bis/shaman-enhancement-60.json`.

- **Icy Veins** (Wordup; gear page updated 17 Dec, talents and stats pages 7 Dec; read on the page in a member's own browser on 30 Dec, because automated fetches get HTTP 403) [T5 fan-icyveins 2026-12-17]: raid build 17/34/0 with Ancestral Knowledge 5/5 and Elemental Weapons 1/3. Pre-raid differs from Wowhead at: Face of The Five Thunders, Pauldrons of The Five Thunders, Premier Centurion's Mail Boots (PvP; the page shows the Alliance name). Channeler's Ring and Arcanoweave Cloak are on both its pre-raid and its affordable list.
  - Stats: weapon DPS, then hit to exactly 8% and no more, Expertise, crit, Int, Str [T5 fan-icyveins 2026-12-07].
  - Low hit: it moves at most the 2 Improved Ghost Wolf points to Tidal Focus, and advises against that unless hit is badly short. It does not support moving 5 Elemental points, so it does not back 12/34/5 [T5 fan-icyveins 2026-12-07].
  - Mana build: 9/34/8 with Convection 5, Tidal Focus 5 and Mindfulness 3 [T5 fan-icyveins 2026-12-07].
  - Enchants: Arcanum of Rapidity on head and legs, Mystic Rugged Armor Kit on feet, Spellblasting or the cheaper Crusader on the weapon [T5 fan-icyveins 2026-12-17].
  - Reals trinkets: it calls Adaptive Combat Assistant (125 Reals) the best of them for its Expertise, but lists it below Heart of Wyrmthalak and Blackhand's Breadth [T5 fan-icyveins 2026-12-17].
- **Wowhead** (Yebb, updated 16 Dec, read on the page) [T5 fan-wowheadguide 2026-12-16]: raid build 17/33/1. Pre-raid: Black Dragonscale Helm, Nacreous Shell Necklace, Spaulders, Arcanoweave Cloak, Chain, Bands, Gauntlets of The Five Thunders, Girdle, Ironfeather Leggings, Treads, Channeler's Ring, Don Julio's Band, Heart of Wyrmthalak, Blackhand's Breadth, The Unstoppable Force, Totem of the Maelstrom. Its author says to move points into Tidal Focus below 8% hit.
- **Method** (Finduz, updated 3 Dec, before the 7 and 15 Dec class changes, read on the page) [T5 fan-method 2026-12-03]: raid build 17/34/0, or 11/32/8 for extra hit and mana. Pre-raid differs from Wowhead at: Face of The Five Thunders, Mark of Fordring, Fists of The Five Thunders, Pristine Scorpid Leggings, Bloodmail Boots, Hand of Justice (second trinket), Totem of Rage.
- **classicwowforever.com** (updated 24 Dec, marked Beta, simmed on a Dwarf; read through a page summary, item names not checked on the page) [T5 fan-cwfbis 2026-12-24]: raid build 17/33/1. Pre-raid differs from Wowhead at: Face of The Five Thunders (Black Dragonscale Helm 0.9 DPS behind), Mark of Fordring, Pauldrons of The Five Thunders, Fists of The Five Thunders, Bloodmail Boots (Windreaver Greaves 0.8 DPS behind), Totem of Rage (its own sim puts Totem of the Maelstrom 5.7 DPS higher).
- **Timesaver** (21 Dec, page summary) [T5 fan-timesaver 2026-12-21]: raid build 17/34/0, or 17/26/8 with Tidal Focus 5/5 while hit is low. Its gear list is an Alliance stat-score list with no Tier 0.5 pieces, so it is not compared slot by slot.
- **RankedBoost** (19 Dec, page summary, lowest confidence) [T5 fan-rankedboost 2026-12-19]: reported to show 12/34/5 as its build. Not verified on the page.

**How this file's targets compare.** All sixteen targets are the pick of at least one of Icy Veins, Wowhead, Method and classicwowforever.com. Eight are the same in all four (back, chest, wrist, waist, both rings, weapon, Heart of Wyrmthalak). The other eight are debated.

### Where there is a debate: every option and the case for it
Rule (26 Dec 2026): when the guides disagree, or our own check disagrees with them, list every option with the case for each, and say what would settle it. "This list" marks the option in the target table above. Copied from the profile with `python scripts/bis_check.py --profile data/bis/shaman-enhancement-60.json --debates-table`; change it there, not here. Guide picks are [T5 fan-wowheadguide 2026-12-16; T5 fan-method 2026-12-03; T5 fan-cwfbis 2026-12-24; T5 fan-icyveins 2026-12-17]; EP figures are estimates [T5 sim-wowsims 2026-12-26].

| Slot | Option | Listed by | The case for it |
|---|---|---|---|
| Talent build | 17/34/0 | — | Published by Icy Veins, Method and Timesaver. Icy Veins runs Ancestral Knowledge 5/5 and Elemental Weapons 1/3 and says either split works. Keeps Improved Stormstrike 2/2 and all 17 Elemental points. Every point of hit has to come from gear, and pre-raid gear tops out at 7%. |
| Talent build | 17/33/1 | — | Published by Wowhead and classicwowforever.com. One Improved Stormstrike point moves to Tidal Focus for 1% hit, and the best pre-raid set then reaches exactly 8%. That set swaps in Nacreous Shell Necklace, Blademaster Leggings and Bloodmail Boots, with the Face to keep the set bonus. |
| Talent build | 12/34/5 (this list) | — | Not any guide's raid build; Icy Veins moves at most 2 points (Improved Ghost Wolf) to Tidal Focus. Tidal Focus 5/5 gives 5% hit, so three hit pieces reach 8% and the helm, neck, legs and boots can be the higher-scoring non-hit ones. Gives up Reverberation 3 and Trial by Fire 2. Not simmed. |
| Talent build | *What settles it* | | A sim of the three builds on the member's own gear, or gear that gives 8% hit without talents |
| Head | Black Dragonscale Helm (this list) | Wowhead | Wowhead's pick; Icy Veins lists it next after the Face. +38 Int, +21 Agi, 1% crit scores 157.9 against the Face's 134.3. With six Five Thunders pieces already worn elsewhere it is 23.6 EP ahead at 12/34/5. |
| Head | Face of The Five Thunders | Icy Veins, Method, classicwowforever.com | Icy Veins', Method's and classicwowforever.com's pick; 0.9 DPS ahead in classicwowforever.com's sim. It counts as a set piece, so it keeps the six-piece bonus when the boots are not Treads. Ahead by 10.9 EP at 17/34/0 and 17/33/1 in our check. |
| Head | *What settles it* | | Which boots are worn: with Treads the helm, with non-set boots the Face |
| Neck | Mark of Fordring (this list) | Method, classicwowforever.com | Method's and classicwowforever.com's pick. +26 AP and 1% crit, 66.7 EP. Ahead by 35.6 EP at 12/34/5, where the necklace's hit would be over the cap. |
| Neck | Nacreous Shell Necklace | Icy Veins, Wowhead | Icy Veins' and Wowhead's pick. Its 1% hit makes it 108.1 EP while hit is short: ahead by 41.4 EP at 17/34/0 and 17/33/1. |
| Neck | *What settles it* | | Total hit: at 8% without the neck, Mark; below that, Nacreous |
| Shoulders | Spaulders of The Five Thunders (this list) | Wowhead, Method | Wowhead's and Method's pick. Stats on file, 108.4 EP with 1% Expertise. |
| Shoulders | Pauldrons of The Five Thunders | Icy Veins, classicwowforever.com | Icy Veins' pick (its page labels it the Elemental version) and classicwowforever.com's, 1.8 DPS ahead of the Spaulders in the latter's sim: a tie. The client's item table has it as the Spirit version (+10 Str, +11 Int, +11 Sta, +10 Spi, +12 spell damage), which scores 64.2 EP here, 44.2 behind. The results disagree. The Spaulders' 1% Expertise rests on fan databases alone; without it they score 58.2 and the Pauldrons win. |
| Shoulders | *What settles it* | | An in-game tooltip of the Spaulders, read at the quest giver before choosing the part 3 reward: with 1% Expertise the Spaulders, without it the Pauldrons |
| Hands | Fists of The Five Thunders (this list) | Method, classicwowforever.com | Method's and classicwowforever.com's pick. 96.0 EP. The 1% crit is confirmed on a member's worn pair, 30 Dec 2026. |
| Hands | Gauntlets of The Five Thunders | Icy Veins, Wowhead | Icy Veins' and Wowhead's pick, both read on the page. The client's item table has it as the mana version (+9 Str, +14 Int, +12 Sta, +12 spell damage, 4 mp5, no crit): 68.6 EP, 27.4 behind the Fists. |
| Hands | *What settles it* | | A sim: the Fists' 1% crit is confirmed and puts them ahead on every weight set here, against two guides that pick the Gauntlets |
| Legs | Ironfeather Leggings (this list) | Icy Veins, Wowhead, classicwowforever.com | Icy Veins', Wowhead's and classicwowforever.com's pick. Icy Veins says to craft whichever of the two is cheaper. +18 Int, +38 spell damage, 1% crit, 137.3 EP. Ahead by 2.0 EP on SixtySim's weights and 0.9 on wowhandbook's, where Intellect is worth slightly more than Strength. |
| Legs | Pristine Scorpid Leggings | Method | Method's pick, and Timesaver's. From the client's item table: +18 Str, +38 spell damage, 1% crit, 137.3 EP. Equal to Ironfeather on our weights; the only difference is Strength in place of Intellect. |
| Legs | *What settles it* | | Nothing needs settling: it is a tie, so keep whichever is owned |
| Feet | Treads of The Five Thunders (this list) | Wowhead | Wowhead's pick; Icy Veins lists them last of its five. The sixth Five Thunders piece (+23 spell damage at six) and 72.3 EP on its own. Best in a finished 12/34/5 set, where Bloodmail's hit is over the cap: 52.2 EP ahead there. |
| Feet | Bloodmail Boots | Method, classicwowforever.com | Method's and classicwowforever.com's pick, and also Timesaver's and RankedBoost's. In-game tooltip: +9 Str, +8 Agi, +10 Sta, +10 Int, 1% hit. Worth 131.6 EP while the hit is usable: the best boots at 17/34/0 and 17/33/1, 13.8 EP ahead of Windreaver Greaves and 59.3 ahead of Treads. |
| Feet | Premier Centurion's Mail Boots | Icy Veins | Icy Veins' pick (PvP boots; its page shows the Alliance name). +22 Sta, +10 Int, +10 spell damage, 1% crit, Ghost Wolf 15% faster. 77.7 EP with no hit and no set piece, so behind Bloodmail while hit is usable and behind Treads once they complete six set pieces. |
| Feet | *What settles it* | | The build and the hit from other slots: below 8% hit without the boots, Bloodmail; at 8% with six set pieces, Treads |
| Ring | Channeler's Ring (this list) | — | With Don Julio's Band, the pick of all four guides, and on Icy Veins' Affordable list too. 121.3 EP while its 1% hit is usable, which is every case except a finished 12/34/5 set. |
| Ring | Painweaver Band | — | No guide's first pick; Method lists it as the cheaper option. In a finished 12/34/5 set the fourth point of hit is over the cap and it scores 52.7 against 44.3: 8.4 EP ahead, a tie. |
| Ring | *What settles it* | | Whether Cloak, Girdle and Don Julio's Band are all worn at 12/34/5 |
| Trinket | Blackhand's Breadth (this list) | Icy Veins, Wowhead, classicwowforever.com | Icy Veins', Wowhead's and classicwowforever.com's pick beside Heart of Wyrmthalak. 1% crit always on, plus a Use effect; a quest reward. |
| Trinket | Hand of Justice | Method | Method's pick beside Heart of Wyrmthalak. Wowhead's tooltip: +12 AP, and a Chance effect (1% on a melee hit to gain 1 extra attack). classicwowforever.com's sim has it 2.8 DPS behind Heart of Wyrmthalak. Trinkets are not scored with weights here. |
| Trinket | *What settles it* | | A sim that compares the two; trinkets are not scored with weights |
| Relic | Totem of the Maelstrom (this list) | Icy Veins, Wowhead | Icy Veins' and Wowhead's pick. Lightning Bolt can also trigger Maelstrom Weapon, at half the chance. classicwowforever.com's own sim puts it 5.7 DPS above the totem that site lists. |
| Relic | Totem of Rage | Method, classicwowforever.com | Method's and classicwowforever.com's pick. Shocks deal 2% more damage, always on. Method's page predates the 7 and 15 Dec class changes. Relics are not scored with weights here. |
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
| Shoulders | Pauldrons of The Five Thunders | +10 Str, +11 Int, +11 Sta, +10 Spi, +12 spell damage | Tier 0.5 set, the version with Spirit. Read from the client's item table [T2 wago 2026-12-26 b:1.60.1.71619] |
| Hands | Gauntlets of The Five Thunders | +9 Str, +14 Int, +12 Sta, +12 spell damage, 4 mp5 | Tier 0.5 set, the version with mana regeneration. Read from the client's item table [T2 wago 2026-12-26 b:1.60.1.71619] |
| Legs | Blademaster Leggings | +24 AP, 1% hit, 1% crit, 2% dodge | The Beast, about 19% |
| Legs | Pristine Scorpid Leggings | +18 Str, +38 spell damage, 1% crit | Leatherworking, BoE. Read from the client's item table [T2 wago 2026-12-26 b:1.60.1.71619] |
| Legs | Bloodmail Legguards | +15 Str, +12 Agi, +16 Sta, +15 Int | Scholomance bosses. A member's in-game tooltip [T2 in-game 2026-12-26] |
| Feet | Windreaver Greaves | +20 Agi, +4 Int, 1% hit | Kirtonos the Herald, about 18% |
| Feet | Bloodmail Boots | +9 Str, +8 Agi, +10 Sta, +10 Int, 1% hit | Scholomance: Doctor Theolen Krastinov, Instructor Malicia, Lady Illucia Barov, Lord Alexei Barov, Lorekeeper Polkelt, The Ravenian. A member's in-game tooltip [T2 in-game 2026-12-26] |
| Feet | Premier Centurion's Mail Boots | +22 Sta, +10 Int, +10 spell damage, 1% crit. Ghost Wolf is 15% faster | PvP reward; rank and cost not recorded. Read from the client's item table [T2 wago 2026-12-26 b:1.60.1.71619] |
| Trinket | Thaelemaches' Talisman | +18 AP, +6 Shadow Resistance, +6 Fire Resistance. Use: Fear all Demons within 15 yards for 6 sec, 5 min cooldown | Source not recorded. Uncommon quality, item level 59, unique-equipped. A member's in-game tooltip [T2 in-game 2026-12-26]; the item and its Use effect are also in the client's item table [T2 wago 2026-12-26 b:1.60.1.71619] |
| Trinket | Hand of Justice | +12 AP. Chance: 1% on a melee hit to gain 1 extra attack | Emperor Dagran Thaurissan, about 17%. Unique-equipped [T2 wowhead-forever 2026-12-26]; the extra-attack effect is also in the client's spell data [T2 wago 2026-12-26 b:1.60.1.71619] |
| Ring | Painweaver Band | +12 AP, +9 Sta, 1% crit | General Drakkisath, about 23%. Equal to Channeler's Ring at 12/34/5 once Cloak, Girdle and Don Julio's Band are worn (see Whole-set check) |
| Ring | Blackstone Ring | +20 AP, +6 Sta, 1% hit | Princess Theradras, about 43% |
| Ring | Signet of Ferocity | +20 AP, +10 Sta, 1% hit | The Watchers, Friendly, 8 Enchanted Thorium Bars |
| Relic | Totem of Rage | Shocks deal 2% more damage | Magmus, about 18%. Effect confirmed in Wowhead's tooltip and the client's spell data [T2 wowhead-forever 2026-12-26; T2 wago 2026-12-26 b:1.60.1.71619] |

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

## Phase 1 raid set: The Spiritcaller's Rage
Read from Wowhead's tooltips [T2 wowhead-forever 2027-01-01 b:1.60.1.71619]. Not scored, and not compared with any guide's raid list yet. Every piece is mail and Shaman only. Each is bought with a raid token and a quest; the tokens, bosses and hand-ins are in `knowledge/gear/shaman-restoration-60-raid.md`, Set tokens.

- **Spiritcaller Crown** (head): +21 Str, +22 Sta, +13 Int, +10 Nature Resistance, 0.8% Expertise, +21 spell damage. Token from Onyxia.
- **Spiritcaller Spaulders** (shoulders): +16 Str, +17 Sta, +12 Int, +8 Nature Resistance, 1.1% Expertise, +14 spell damage. Token from Kathris, Hyjal Summit.
- **Spiritcaller Armor** (chest): +22 Str, +21 Sta, +20 Int, +10 Nature Resistance, 1% crit, +13 spell damage. Token from Valdrus Blackthorne, Hyjal Summit.
- **Spiritcaller Grips** (hands): +16 Str, +15 Sta, +12 Int, +8 Nature Resistance, 1% hit, +14 spell damage. Token from Ravus, Barrow Deeps.
- **Spiritcaller Leggings** (legs): +20 Str, +21 Sta, +17 Int, +10 Nature Resistance, 1% crit, +13 spell damage. Token from the Cache of the Warden.
- **Spiritcaller Treads** (feet): +17 Str, +11 Sta, +10 Int, +8 Nature Resistance, 1% crit, +15 spell damage. Token from Tracker Stillwind, Hyjal Summit.
- **Set bonuses:** 2 pieces 1% attack speed and casting speed; 3 pieces beneficial Air and Earth totems reach 10 yards further; 4 pieces +24 AP, and +36 AP against Elementals; 5 pieces Stormstrike's cooldown is 0.5 sec shorter.

## Talents
- **12/34/5** (a low-hit variation, not the guides' raid build) while gear gives less than 8% hit: Concussion 5, Elemental Devastation 3, Call of Flame 3, Elemental Focus 1; Thundering Strikes 5, Ancestral Knowledge 3, Mental Dexterity 3, Elemental Weapons 3, Shamanistic Focus 1, Flurry 5, Stormstrike 1, Improved Ghost Wolf 2, Spirit Weapons 1, Mental Quickness 2, Improved Stormstrike 2, Maelstrom Weapon 5, Rage of the Farseer 1; Tidal Focus 5. **What changed from the published 17/34/0:** 5 Elemental points (Reverberation 3, Trial by Fire 2) moved to Tidal Focus 5 in Restoration. **How far from the guides:** the direction is published, the exact split is not confirmed. Wowhead's author says to move points into Tidal Focus below 8% hit; Method lists 11/32/8 and Timesaver 17/26/8 with Tidal Focus 5/5 for low hit; RankedBoost is reported to show 12/34/5 itself, unverified (see Published guides). **Why:** Tidal Focus gives 5% hit, worth about 385 EP at 77 per 1% while the player is below the cap, and pre-raid gear alone cannot reach 8%. **What it gives up:** shorter Shock cooldowns and stronger Fire Nova and Magma Totem; no sim in this file prices that. **Go back to 17/34/0 when** gear alone gives 8% hit or a sim shows the Elemental points are worth more. It has not been simmed.
- **17/34/0** once gear alone gives 8% hit, which needs a raid weapon with hit (see Whole-set check): the Tidal Focus points become Reverberation 3 and Trial by Fire 2. Icy Veins, Method and Timesaver list 17/34/0; Wowhead and classicwowforever.com list 17/33/1, the same build with one Improved Stormstrike point moved to Tidal Focus (see Published guides).
- **8/32/11** if mana runs out in boss fights: keeps Water Shield, Mindfulness 3 and Totemic Focus 2, and drops Improved Ghost Wolf and most of the Elemental points.

## Raid rotation
1. Before the pull: Windfury Weapon, Lightning Shield, then Strength of Earth, Magma, Mana Spring and Windfury totems.
2. Magma Totem and Flame Shock stay up. Rage of the Farseer on the pull and on cooldown.
3. Stormstrike, then Lightning Bolt at exactly 5 Maelstrom Weapon stacks, then Earth Shock, then Fire Nova.
4. Never cast Lightning Bolt below 5 stacks; it resets the swing timer.

What each button adds [T5 sim-sixtysim 2026-12-26]: Stormstrike 126 DPS, Earth Shock 106, Lightning Bolt 63, Fire Nova 52, Magma Totem 32, Flame Shock 29. When farming single mobs, skip totems and Flame Shock to save mana.

## Consumables
Sim gains [T5 sim-sixtysim 2026-12-25]: Flask of Supreme Power 50 DPS, Juju Power 16, Major Mana Potion 15, Elemental Sharpening Stone 12, Greater Arcane Elixir 12, Smoked Desert Dumplings 10, Juju Might 9.5, Demonic Rune 8. Sharpening stones work alongside Windfury Weapon. World buffs do nothing inside raids. Exact stacking rules are not confirmed.

## Health options
Stamina gives 15 health per point above the first 20 since 1 Dec [T1 blizz-forum 2026-12-01]. Two armory readings of one member agree: 19 more Stamina, 285 more health [T2 in-game 2026-12-31]. The checker scores Stamina as 0, so weigh health separately. Effects are from the client's tables [T2 wago 2026-12-31 b:1.60.1.71619]. Prices are Auction House, US Normal Horde, from goldcap.gg [T5 fan-itemdb 2026-12-31].

| Option | Effect | Health | Price or source |
|---|---|---|---|
| Elixir of Greater Fortitude | Use: +400 maximum health for 1 hr | 400 | About 35s. Alchemy |
| Elixir of Brute Force | Use: +18 Str and +18 Sta for 1 hr | 270 | About 1g 25s |
| Rumsey Rum Black Label | Use: +15 Sta for 15 min | 225 | About 28s |
| Prowler Steak (food) | Use: +25 Str and +10 Sta for 15 min | 150 | No Horde price found; source not recorded |
| Dirge's Kickin' Chimaerok Chops (food) | Use: +25 Sta for 15 min | 375 | Not recorded |
| Flask of the Titans | Use: +1,200 maximum health for 2 hr | 1,200 | About 16g 50s |
| Flask of Natural Precision | Use: +30 Sta for 2 hr. In Mount Hyjal, Hyjal Summit and Barrow Deeps also 2% less chance to be dodged or parried | 450 | About 27g 45s |
| Flask of Natural Aggression | Use: +30 Sta for 2 hr. In the same three zones also 2% crit | 450 | About 37g 60s |
| Lesser Arcanum of Constitution (head or legs) | +150 health | 150 | Quest from Mathredis Firestar, Burning Steppes (65.0, 23.6): 30g, Libram of Constitution (about 1g 50s), Black Diamond, Lung Juice Cocktail, 4 Night Dragon's Breath [T5 fan-itemdb 2026-12-31] |
| Superior Stamina (wrist) | +9 Sta | 135 | Enchanting |
| Greater Stamina (feet) | +7 Sta | 105 | Enchanting |
| Power Word: Fortitude, top rank | +70 Sta for 1 hr | 1,050 | A Priest in the raid |

- One flask at a time [T2 wago 2026-12-31 b:1.60.1.71619]. A flask of Natural Accuracy (2% hit) and one of Natural Swiftness (2% haste) also exist [T2 wago 2026-12-31 b:1.60.1.71619].
- Which elixirs, rum and food stack with each other is not confirmed. Try them one at a time and watch the buff bar.

## Two Shamans in a 10-player raid
- Windfury, Grace of Air, Strength of Earth and Flametongue Totems are raid-wide, and Grace of Air stacks with Windfury [T1 blizz-forum 2026-10-16].
- Mana Spring, Mana Tide, Healing Stream, Tremor and Stoneskin reach only the Shaman's own group. Two of the same totem do not stack [T5 fan-conquestcapped 2026-12-26].
- Put one Shaman in each group. The Enhancement Shaman drops Windfury and Strength of Earth; the other drops Grace of Air.

## Enchants
Every effect below was read from the client's enchantment table [T2 wago 2026-12-26 b:1.60.1.71619]. Which enchant is best per slot is the guides' pick [T5 fan-conquestcapped 2026-12-26], not confirmed by a sim here. An item holds one enchant: armor kits and Arcanums replace each other.

| Slot | Enchant | Effect | Note |
|---|---|---|---|
| Weapon | Crusader | Chance: +100 Str for 15 sec and a heal | Guides disagree: some prefer Revelation, or Spellblasting (+65 spell power on a two-hander) |
| Head, legs | Arcanum of Rapidity | 1% haste | About 25 EP on this file's weights |
| Head, legs | Lesser Arcanum of Voracity | +8 Str (also made as +8 Int or +8 Agi) | About 18 EP |
| Chest, legs, hands, feet | Forceful Rugged Armor Kit | +10 AP, +40 armor | 10 EP. Leatherworking; item level 35 and up. The cheap choice for legs |
| Chest, legs, hands, feet | Mystic Rugged Armor Kit | +6 spell power, +40 armor | 9 EP |
| Chest | Greater Stats | +4 all stats | Cheaper: Stats, +3 |
| Hands | Superior Strength | +15 Str | |
| Wrist | Superior Strength | +9 Str | |
| Feet | Greater Agility | +7 Agi | |
| Back | Agility | +5 Agi | |
| Neck | Strength | +5 Str | |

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

- **Set bonuses, from the client's item-set table** [T2 wago 2026-12-26 b:1.60.1.71619]. Set "The Five Thunders" (Bindings, Boots, Coif, Cord, Gauntlets, Kilt, Pauldrons, Vest): 2 pieces +8 all resistances; 4 pieces **Chance:** on spell cast, +65 spell damage and healing for 10 sec; 6 pieces +23 spell damage and healing; 8 pieces +200 armor. A second, Shaman-only set of the same name (pieces named Wrists, Waist, Shoulders, Legs, Helm, Gloves, Boots, Chest of The Five Thunders, same stats as the first): 2 pieces +8 all resistances; 3 pieces 8 mp5; 4 pieces **Chance:** on melee swing or spell cast, +65 spell damage and healing for 10 sec; 5 pieces **Chance:** 5% when struck in melee to disarm the attacker for 4 sec; 6 pieces +23 spell damage and healing.
- **Set bonuses with the Strength pieces, settled 30 Dec.** Blizzard's armory page for a member wearing Bands, Fists and Girdle shows them as 3 of 8 in "The Five Thunders": 2 pieces +8 all resistances; 3 pieces 8 mana per 5 sec; 4 pieces **Chance:** on melee swings and spell casts, +65 spell damage and healing for 10 sec; 5 pieces **Chance:** 5% when struck to disarm the attacker for 4 sec, once every 60 sec; 6 pieces +23 spell damage and healing [T2 in-game 2026-12-30].
- **Open: the Strength pieces are not in the client's item table.** The table on disk holds only part of the game's items. It has no item named Bands, Fists, Girdle, Spaulders, Treads, Chain or Face of The Five Thunders, so the stats of Spaulders, Treads, Chain and Face rest on the fan databases alone. The client's Boots of The Five Thunders reads +12 Str, +12 Int, +13 Sta, +10 Spi, +12 spell damage, 4 mp5 [T2 wago 2026-12-26 b:1.60.1.71619], close to this file's Treads but not the same. A member's in-game tooltip of any Strength piece would settle it.
- Fees: 20g for part 1, 80g for part 2, 120g for part 4, plus materials.

### The other version of each piece
Read from the client's item table [T2 wago 2026-12-26 b:1.60.1.71619]. These carry Spirit or mana regeneration where the Strength pieces carry hit, crit or Expertise. They count toward the set.

| Slot | Item | Stats | Where |
|---|---|---|---|
| Head | Coif of The Five Thunders | +21 Int, +22 Sta, +12 Spi, +14 spell damage, 1% crit | Tier 0.5 part 4 [T2 wago 2026-12-26 b:1.60.1.71619] |
| Shoulders | Pauldrons of The Five Thunders | +10 Str, +11 Int, +11 Sta, +10 Spi, +12 spell damage | Tier 0.5 part 3 [T2 wago 2026-12-26 b:1.60.1.71619] |
| Chest | Vest of The Five Thunders | +12 Str, +17 Int, +17 Sta, +16 Spi, +14 spell damage, 1% crit | Tier 0.5 part 4 [T2 wago 2026-12-26 b:1.60.1.71619] |
| Wrist | Bindings of The Five Thunders | +9 Int, +10 Sta, +9 Spi, +8 spell damage | Tier 0.5 part 1 [T2 wago 2026-12-26 b:1.60.1.71619] |
| Hands | Gauntlets of The Five Thunders | +9 Str, +14 Int, +12 Sta, +12 spell damage, 4 mp5 | Tier 0.5 part 2 [T2 wago 2026-12-26 b:1.60.1.71619] |
| Waist | Cord of The Five Thunders | +10 Str, +11 Int, +11 Sta, +12 spell damage, 4 mp5 | Tier 0.5 part 2 [T2 wago 2026-12-26 b:1.60.1.71619] |
| Legs | Kilt of The Five Thunders | +10 Str, +17 Int, +17 Sta, +16 Spi, +11 spell damage | Tier 0.5 part 3 [T2 wago 2026-12-26 b:1.60.1.71619] |
| Feet | Boots of The Five Thunders | +12 Str, +12 Int, +13 Sta, +10 Spi, +12 spell damage, 4 mp5 | Tier 0.5 part 3 [T2 wago 2026-12-26 b:1.60.1.71619] |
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
