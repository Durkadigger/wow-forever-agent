# WoW Forever — Restoration Shaman raid list (Phase 1: Barrow Deeps, Hyjal Summit, Onyxia)

Data as of: 2027-01-01 b:1.60.1.71619
Provenance: [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] for item stats, which boss drops each item and the drop chance (Wowhead's Forever tooltips and loot counts) unless a line carries its own tag. Which item is best in each slot is the guides' pick, tier 5, tagged where it appears.
Source: Wowhead Forever item tooltips and loot tables, and the Wowhead and Icy Veins Restoration Shaman guides, read 31 Dec 2026. Method: `docs/bis-method.md`. Pre-raid gear is in `knowledge/gear/shaman-restoration-60.md`.

Default assumptions: Horde, raid healing, talents 0/10/41. Not simmed: the targets are the guides' list, re-added as a whole set by `scripts/bis_check.py` on Healing Power, with a second pass on wowhandbook's mana weights.
Machine-readable profile: `data/bis/shaman-restoration-60-raid.json`.

**Drop chances** are Wowhead's Forever loot counts. Umbrinoth has 13 recorded loots, so his numbers mean little yet. Mave Whisperwind (353), Lady Starsong (328) and Valdrus Blackthorne (483) are thin too.

## Raid targets (Phase 1)
Wowhead (Woah, updated 27 Dec) [T5 fan-wowheadguide 2026-12-31] and Icy Veins (Seksixeny, updated 28 Dec) [T5 fan-icyveins 2026-12-31] print the same list. Method's page was last updated on 3 Dec, before the raids opened, and lists no raid drops [T5 fan-method 2026-12-31].

| Slot | Item | Stats | Where |
|---|---|---|---|
| Weapon | Gallowsbough (2H staff) | 49.85 DPS, 3.30 speed, +24 Sta, +32 Int, 1.5% crit, +184 healing, +61 spell damage | Khalith the Dreadspinner, Barrow Deeps, 11.7% |
| Head | Circlet of Preserved Moments | +26 Int, +86 healing, +29 spell damage | Del'lynar Songwood (Del'lynar's Effects), Barrow Deeps, 5.0%. Cloth |
| Neck | Umbrinoth's Heart | +12 Sta, +10 Int, +11 Spi, +40 healing, +13 spell damage | Umbrinoth, Barrow Deeps, 15.4% of 13 loots |
| Shoulders | Final Bloom Spaulders | +20 Int, 4 mp5, +55 healing, +18 spell damage | Valdrus Blackthorne, Hyjal Summit, 15.1%. Mail |
| Back | Shroud of Vitality | +8 Sta, +7 Int, +15 Spi, +37 healing, +12 spell damage | Elder Minderel, Hyjal Summit, 11.4% |
| Chest | Gloomhide Chestguard | +21 Int, +15 Spi, 1% crit, +68 healing, +23 spell damage | Old Gloomlurker, Hyjal Summit, 6.8%. Mail |
| Wrist | Shackles of Lost Sisters | +15 Sta, +13 Spi, +42 healing, +14 spell damage | Kathris, Hyjal Summit, 3.1%. Cloth |
| Hands | Hands of the Ancestors | +16 Int, +16 Spi, +53 healing, +18 spell damage | Elder Tangleclaw, Barrow Deeps, 6.3%. Leather |
| Waist | Belt of Restorative Gales | +15 Int, +15 Spi, +59 healing, +20 spell damage | Sylvestris Dusksong, Hyjal Summit, 13.7%. Cloth |
| Legs | Chaps of Faded Reverie | +27 Int, 8 mp5, +66 healing, +22 spell damage | Nythus the Dreambound (Dreambound Cache), Hyjal Summit, 9.2%. Leather |
| Feet | Footpads of the Sisterhood | +16 Sta, +12 Int, +16 Spi, +48 healing, +16 spell damage | Mave Whisperwind, Hyjal Summit, 13.3%. Leather |
| Ring 1 | Astraea's Promise | +10 Sta, +11 Int, +14 Spi, +40 healing, +13 spell damage | Vaelorian, Hyjal Summit, 2.6%. Icy Veins gives the Time-Lost Battalion as the source |
| Ring 2 | Warden's Signet of Resolve | +10 Sta, +15 Spi, +39 healing, +13 spell damage | The Watchers, Exalted |
| Trinket 1 | Serenity Field | +21 healing, +7 spell damage. Use: +72 Spi for 15 sec, 6 min cooldown | Pix Xizzix, Booty Bay: 125 Reals |
| Trinket 2 | Second Wind | +15 healing, +5 spell damage. Use: restores 63 mana a second for 10 sec, doubled in Mountainous areas, 15 min cooldown | Golem Lord Argelmach, Blackrock Depths, 22.0% |
| Relic | Totem of Sustaining | Water Shield has 1 more charge | Zone drop, Scholomance [T5 fan-wowheadguide 2026-12-31] [T2 in-game 2026-12-31] |

- **Four of the thirteen raid pieces are in Barrow Deeps** (staff, head, neck, hands) and eight are in Hyjal Summit. The thirteenth is a reputation ring.
- **Onyxia** drops one Restoration item on either guide's list: Matron's Call, a one-hand mace (see Stand-ins).
- **Both trinkets are the pre-raid trinkets.** Neither guide lists a raid trinket.
- **Relic:** both guides pick Polished Driftwood Icon, which binds when picked up and is made by Enchanting. Totem of Sustaining is Wowhead's second pick.
- **Head:** Wowhead marks Hood of Twisted Renewal as equal best with the Circlet.

## Whole-set check (31 Dec 2026)
Run: `python scripts/bis_check.py --profile data/bis/shaman-restoration-60-raid.json`. Weapon, trinkets and relic are not scored with weights.

- **The raid list carries 853 healing on items** (633 over the twelve armor, neck and ring slots, plus Gallowsbough 184, Serenity Field 21 and Second Wind 15). The finished pre-raid list carries 683.
- **Where the raid list gains most over the finished pre-raid list:** shoulders +40, weapon +34, feet +33, legs +29, hands +22. Head and wrist are +13, chest +11, ring +8 and +3, neck +7, waist +6.
- **Back:** Hide of the Wild, the pre-raid cloak, has 5 more healing than Shroud of Vitality. The Shroud wins on the mana weights (+15 Spi). A tie.
- **Rings:** Darkened Apotheosis Signet has 1 more healing than Warden's Signet of Resolve and drops from a boss; the Signet needs Exalted. A tie.
- **Legs:** Lucid Slumber Leggings are 2 healing behind the Chaps. A tie on healing; the Chaps carry 8 mp5.
- **On the mana weights** back, feet (Sayaadstep Sandals), wrist (Spiritbound Wristguards) and the second ring (Votive Ring) change.
- **The Spiritcaller set** does not reach the raid list on healing: five pieces with the 4-piece bonus give 195 healing over slots where the targets give 323.

## Stand-ins: other raid drops
Worth taking if the target has not dropped. Ranks are Wowhead's "Great" rows [T5 fan-wowheadguide 2026-12-31].

| Slot | Item | Stats | Where |
|---|---|---|---|
| Weapon | Taldramir, the Whispering Wood (2H staff, legendary) | 51.67 DPS, 3.00 speed, +11 Sta, +40 Int, +16 Spi, +188 healing, +62 spell damage. Chance: a healing spell places a wisp that heals 720 over 18 sec, or all at once if the target falls below 20% health | Legendary quest line, started by a drop from Nythus the Dreambound, Hyjal Summit [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Weapon | Matron's Call (main-hand mace) | 34.35 DPS, 2.30 speed, +9 Sta, +5 Int, +11 Spi, +184 healing, +61 spell damage. Chance: a healing spell calls an Onyxia Whelpling for 15 sec, 45 sec cooldown | Onyxia, Onyxia's Lair, 9.5% |
| Weapon | Fang of the Forlorn (main-hand dagger) | 34.12 DPS, 1.70 speed, +14 Sta, +13 Spi, +184 healing, +61 spell damage, +18 more healing in Snowy areas | Elder Minderel, Hyjal Summit, 11.4% |
| Weapon | Despair's End (off-hand) | +15 Sta, +13 Int, +33 healing, +11 spell damage | Nythus the Dreambound (Dreambound Cache), Hyjal Summit, 13.0% |
| Weapon | Evergreen Shield (shield) | 2468 armor, 44 block, +16 Sta, 1% crit, +23 healing, +8 spell damage | Blacksmithing, binds when equipped. Auction House 245g [T5 fan-itemdb 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Head | Hood of Twisted Renewal | +22 Int, +16 Spi, 2% crit, +29 healing, +10 spell damage | Ancient of Decay, Hyjal Summit, 10.9%. Cloth |
| Head | Crystalheart Skullcap | +24 Int, +23 Spi, +55 healing, +18 spell damage | Amethrax, Barrow Deeps, 6.0%. Mail |
| Head | Phantomspeaker Mask | +19 Sta, +24 Int, +15 Spi, 1% crit, +35 healing, +12 spell damage, +18 more healing in Haunted areas | Kathris, Hyjal Summit, 13.8%. Mail |
| Head | Spiritcaller Helmet | +21 Sta, +18 Int, +17 Spi, 5 mp5, +10 Nature Resistance, +34 healing, +11 spell damage | Quest: The Eyes of the Spire, Mount Hyjal. Shaman only. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Neck | Whisperchain Amulet | +13 Sta, +10 Shadow Resistance, 1% crit, +24 healing, +8 spell damage | Kathris, Hyjal Summit, 15.6% |
| Shoulders | Shoulders of the First Priestess | +11 Sta, +10 Int, +24 Spi, +35 healing, +12 spell damage | Anara Chillwind, Hyjal Summit, 9.8%. Cloth |
| Shoulders | Spritewing Mantle | +11 Sta, +26 Int, 1% crit, +31 healing, +10 spell damage | Vaelorian, Hyjal Summit, 10.9%. Cloth |
| Shoulders | Spiritcaller Epaulets | +17 Sta, +16 Int, +14 Spi, +8 Nature Resistance, +29 healing, +10 spell damage | Quest: The Weight of the World, Mount Hyjal. Shaman only. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Back | Hide of the Wild | +10 Int, +8 Sta, +42 healing, +14 spell damage | Leatherworking, binds when equipped. The pre-raid cloak |
| Back | Cloak of Wild Majesty | +11 Sta, +11 Int, +6 Spi, 1% haste, +33 healing, +11 spell damage | Valdrus Blackthorne, Hyjal Summit, 12.0% |
| Chest | Robe of Unseen Whispers | +18 Sta, +18 Int, +19 Spi, +51 healing, +17 spell damage | Old Gloomlurker, Hyjal Summit, 12.8%. Cloth |
| Chest | Demonhide Harness | +23 Sta, +13 Int, +20 Spi, 1% crit, +44 healing, +15 spell damage | Umbrinoth, Barrow Deeps, 7.7% of 13 loots. Leather |
| Chest | Echoesworn Brigandine | +18 Sta, +27 Int, +20 Spi, +37 healing, +12 spell damage | Vaelorian, Hyjal Summit, 11.4%. Leather |
| Chest | Spiritcaller Breastplate | +23 Sta, +22 Int, +19 Spi, +10 Nature Resistance, +37 healing, +12 spell damage | Quest: Heart of Flesh, Heart of Stone, Mount Hyjal. Shaman only. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Wrist | Spiritbound Wristguards | +10 Sta, +9 Int, +15 Spi, +29 healing, +10 spell damage | Vaelorian, Hyjal Summit, 10.1%. Mail |
| Wrist | Vambraces of Echoing Stone | +8 Sta, +7 Int, 1% crit, +23 healing, +23 spell damage | Amethrax, Barrow Deeps, 2.7%. Mail |
| Wrist | Snowdrift Bindings | +12 Sta, +19 Int, 0.5% crit, +18 healing, +6 spell damage | Elder Minderel, Hyjal Summit, 13.3%. Mail |
| Hands | Last Seer's Handwraps | +15 Sta, +21 Int, +10 Spi, +33 healing, +11 spell damage | Old Gloomlurker, Hyjal Summit, 11.3%. Cloth |
| Hands | Grips of Tortured Worlds | +15 Sta, +23 Int, 1.5% crit, +33 healing, +11 spell damage, loses 15 Spirit | Umbrinoth, Barrow Deeps, 15.4% of 13 loots. Cloth |
| Hands | Gloves of Distant Self | +16 Int, 1.5% crit, +25 healing, +25 spell damage | Del'lynar Songwood (Del'lynar's Effects), Barrow Deeps, 4.5%. Cloth |
| Hands | Spiritcaller Gauntlets | +16 Sta, +24 Int, +8 Nature Resistance, +29 healing, +10 spell damage | Quest: Blood Pact, with the hands token from Ravus, Barrow Deeps. Shaman only. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Waist | Grovemender's Cinch | +11 Sta, +19 Int, 1% crit, +44 healing, +15 spell damage | Mave Whisperwind, Hyjal Summit, 10.2%. Mail |
| Waist | Girdle of Soothing Winds | +16 Sta, +21 Int, 1% crit, +37 healing, +12 spell damage | Sylvestris Dusksong, Hyjal Summit, 12.0%. Mail |
| Waist | Defiance Waistcord | +11 Sta, +12 Int, +19 Spi, 1% crit, +33 healing, +11 spell damage | Umbrinoth, Barrow Deeps, 15.4% of 13 loots. Cloth |
| Legs | Lucid Slumber Leggings | +17 Sta, +18 Int, +19 Spi, +64 healing, +21 spell damage | Nythus the Dreambound (Dreambound Cache), Hyjal Summit, 14.4%. Cloth |
| Legs | Kilt of Eternal Devotion | +16 Sta, +27 Int, +12 Spi, 1% crit, +44 healing, +15 spell damage | Darlissa, Barrow Deeps, 9.8%. Mail |
| Legs | Spiritcaller Pants | +23 Sta, +22 Int, +15 Spi, +10 Nature Resistance, 1% crit, +29 healing, +10 spell damage | Quest: A Kingly Tribute, Barrow Deeps [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Shaman only. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Feet | Spiritcaller Greaves | +16 Sta, +14 Int, +13 Spi, +8 Nature Resistance, +40 healing, +13 spell damage | Quest: The Path of Frost, Hyjal Summit [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Shaman only. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Feet | Sayaadstep Sandals | +12 Sta, +25 Int, +11 Spi, +37 healing, +13 spell damage | Darlissa, Barrow Deeps, 12.6%. Cloth |
| Feet | Footwraps of Serenity | +18 Sta, +11 Int, +18 Spi, 1% crit, +29 healing, +10 spell damage | Lady Starsong, Hyjal Summit, 16.5%. Cloth |
| Ring | Darkened Apotheosis Signet | +10 Sta, +9 Int, +40 healing, +13 spell damage, Fear effects are 5% less likely to hit you | Valdrus Blackthorne and The Wild King, Hyjal Summit, 15.5% |
| Ring | Votive Ring | +10 Sta, +10 Int, +11 Spi, +33 healing, +11 spell damage | Bandalar, Summit Guardian, Hyjal Summit, 10.4% |

- **The Spiritcaller** is the Shaman class set of the Phase 1 raids, bought with a raid token and a quest (see Set tokens below) [T2 wowhead-forever 2027-01-01 b:1.60.1.71619]: 2 pieces +10 Spirit; 3 pieces beneficial Fire and Water totems reach 10 yards further; 4 pieces +26 healing and +9 spell damage; 5 pieces Riptide's cooldown is 1 sec shorter [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. All six healing pieces are in the table above. Neither guide's list uses one.
- **Spiritcaller in the client** [T2 wago 2026-12-31 b:1.60.1.71619]: three six-piece Shaman sets exist, The Spiritcaller, The Spiritcaller's Rage and The Spiritcaller's Storm. The client also has crafting patterns for the legs, hands, shoulders and feet of each; how those patterns are used is not known. The snapshot holds no Phase 1 raid drops.
- **One-hand weapons.** Matron's Call and Fang of the Forlorn carry +184 healing, the same as Gallowsbough, and leave the off-hand free for Lei of the Lifegiver (+37) or Despair's End (+33). The two-hand enchant (+100) is what keeps a staff ahead; see the debates in the profile.

## Set tokens (The Spiritcaller)
Read from Wowhead's token tooltips, loot counts and quest pages [T2 wowhead-forever 2027-01-01 b:1.60.1.71619]. Each slot has three tokens: "of the Harbinger" for Warrior, Shaman and Warlock, "of the Warden" for Hunter, Mage and Druid, "of the Sentinel" for Paladin, Rogue and Priest. A token binds when picked up. It is handed to Loren Ravenlock with one or two dungeon items, and the Shaman then chooses one of three pieces: the healing one (The Spiritcaller), the Strength one (The Spiritcaller's Rage) or the third (The Spiritcaller's Storm).

| Piece | Token | Drops from | Chance | Quest | Also hand in |
|---|---|---|---|---|---|
| Head | Corrupted Helm of the Harbinger | Onyxia, Onyxia's Lair | 58.3% | The Eyes of the Spire | Eye of Blackhand and Eye of Drakkisath, Blackrock Spire |
| Shoulders | Corrupted Pauldrons of the Harbinger | Kathris, Hyjal Summit | 54.6% (917 of 1,679) | The Weight of the World | Mantle of the Grand Crusader and Shattered Pauldron of Rivendare, Stratholme |
| Chest | Corrupted Chestguard of the Harbinger | Valdrus Blackthorne, Hyjal Summit. Also listed for The Wild King, with no count | 52.8% (255 of 483) | Heart of Flesh, Heart of Stone | Direhorn Matriarch's Heart and Stone Heart of the Watcher, the Shaper's Terrace |
| Hands | Corrupted Gloves of the Harbinger | Ravus, Barrow Deeps | 36.2% (303 of 836) | Blood Pact | Blood of Immol'thar, Dire Maul |
| Legs | Corrupted Leggings of the Harbinger | Cache of the Warden, a chest. Which boss opens it was not read | 36.1% (88 of 244) | A Kingly Tribute | Crown Jewels of Eldre'Thalas from the Gordok Tribute Chest, Dire Maul |
| Feet | Corrupted Boots of the Harbinger | Tracker Stillwind, Hyjal Summit | 54.4% (589 of 1,082) | The Path of Frost | Everfrost Sample and Gandling's Signet Ring, Scholomance |

- The reward choice was read for the head, shoulders, chest and hands quests. For legs and feet the three Shaman pieces exist (Pants, Leggings, Kilt; Greaves, Treads, Boots) but the quest's reward list was not read.
- Not read: where Loren Ravenlock stands, where the dungeon items drop inside each dungeon, and whether they drop without the quest.

## By raid and boss
Target pieces first, then the other drops above.

| Raid | Boss | Target | Also |
|---|---|---|---|
| Barrow Deeps | Khalith the Dreadspinner | Gallowsbough (weapon) | |
| Barrow Deeps | Elder Tangleclaw | Hands of the Ancestors | |
| Barrow Deeps | Del'lynar Songwood | Circlet of Preserved Moments (head) | Gloves of Distant Self |
| Barrow Deeps | Umbrinoth | Umbrinoth's Heart (neck) | Demonhide Harness, Defiance Waistcord, Grips of Tortured Worlds |
| Barrow Deeps | Amethrax | | Crystalheart Skullcap, Vambraces of Echoing Stone |
| Barrow Deeps | Darlissa | | Kilt of Eternal Devotion, Sayaadstep Sandals |
| Hyjal Summit | Valdrus Blackthorne | Final Bloom Spaulders | Cloak of Wild Majesty, Darkened Apotheosis Signet |
| Hyjal Summit | Elder Minderel | Shroud of Vitality (back) | Fang of the Forlorn, Snowdrift Bindings |
| Hyjal Summit | Old Gloomlurker | Gloomhide Chestguard | Robe of Unseen Whispers, Last Seer's Handwraps |
| Hyjal Summit | Kathris | Shackles of Lost Sisters (wrist) | Phantomspeaker Mask, Whisperchain Amulet |
| Hyjal Summit | Sylvestris Dusksong | Belt of Restorative Gales | Girdle of Soothing Winds |
| Hyjal Summit | Nythus the Dreambound | Chaps of Faded Reverie (legs) | Lucid Slumber Leggings, Despair's End, the legendary staff's first step |
| Hyjal Summit | Mave Whisperwind | Footpads of the Sisterhood | Grovemender's Cinch |
| Hyjal Summit | Vaelorian | Astraea's Promise (ring) | Spritewing Mantle, Echoesworn Brigandine, Spiritbound Wristguards |
| Hyjal Summit | Ancient of Decay | | Hood of Twisted Renewal |
| Hyjal Summit | Anara Chillwind | | Shoulders of the First Priestess |
| Hyjal Summit | Lady Starsong | | Footwraps of Serenity |
| Hyjal Summit | Bandalar, Summit Guardian | | Votive Ring |
| Onyxia's Lair | Onyxia | | Matron's Call |
| Reputation | The Watchers, Exalted | Warden's Signet of Resolve (ring) | |
