# WoW Forever — Restoration Shaman at level 60 (pre-raid and Phase 1)

Data as of: 2027-01-01 b:1.60.1.71619
Provenance: [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] for item stats, sources and drop chances (Wowhead's Forever database, tooltips and kill counts) unless a line carries its own tag. Guide picks, stat orders and Auction House prices are tier 5 and are tagged where they appear. Verify an item against a member's own tooltip before spending a lot of gold on it.
Source: Wowhead Forever item and spell tooltips, the Wowhead, Icy Veins and Method Restoration Shaman guides, wowhandbook.com stat weights, the client's spell table and Gold Capped prices (US Normal, Horde), all read 31 Dec 2026. Method: `docs/bis-method.md`.

Default assumptions: Horde, raid healing, talents 0/10/41, pre-raid gear. No sim of Restoration Shaman healing was found, so nothing here is simmed: the targets are the published guides' lists, re-added as a whole set by `scripts/bis_check.py`.
Machine-readable profile for `scripts/bis_check.py`: `data/bis/shaman-restoration-60.json`. Change a weight, build or guide pick there and here together.

**How stats are written in this file.** Healing and spell damage are listed apart on every item ("+33 healing, +11 spell damage"), because the checker scores healing and shows spell damage without scoring it. Where the tooltip says "damage and healing by up to N" or "spell power N", both are written as N.

## How the spec decides the gear
- Healing Power is first in every stat order read. What follows it is where the guides split [T5 fan-wowheadguide 2026-12-31] [T5 fan-icyveins 2026-12-31] [T5 fan-method 2026-12-31] [T5 fan-wowhandbook 2026-12-31]:

| Source | Order after Healing Power |
|---|---|
| Method | Crit, Intellect, mana per 5 sec, Spirit |
| wowhandbook | Intellect, then Spirit and mana per 5 sec level, then crit, Stamina |
| ForeverSpec | Intellect, then mana per 5 sec and Spirit, then crit |
| Timesaver | Crit, haste, Intellect, Spirit, mana per 5 sec |

- Hit does nothing for heals. Tidal Focus gives 5% hit and cuts the mana cost of healing spells by 10% (`knowledge/talents-shaman.md`); only the mana half matters here.
- Hit and crit are one stat each for melee, ranged and spells in Forever, so 1% crit on an item is 1% healing crit.
- "Spell power" on a Forever tooltip adds to damage and healing alike. The set bonuses and Arcanum of Focus below are read that way [T2 wowhead-forever 2026-12-31 b:1.60.1.71619].

## Stat weights (healing = 1)
Two profiles, as `docs/bis-method.md` asks for a healer. Neither is a sim.

| Stat | More healing | More mana (wowhandbook) |
|---|---|---|
| Healing | 1 | 1 |
| Mana per 5 sec | 0 | 1.79 |
| Intellect | 0 | 1.51 |
| Spirit | 0 | 0.72 |
| 1% crit | 0 | 5.8 |
| Stamina | 0 | 0.1 |

- **More healing** counts Healing Power alone. It is the one stat every guide puts first, and it is what the Wowhead and Icy Veins lists are built on. The targets below are written for it.
- **More mana** is wowhandbook's published weight table [T5 fan-wowhandbook 2026-12-31], the only numeric weights found. Use its picks if mana runs out before the boss dies.
- A gap of 10 points or less between two whole sets is treated as a tie.

## Pre-raid targets
| Slot | Item | Stats | Where |
|---|---|---|---|
| Weapon | Glowing Brightwood Staff (2H staff) | +29 Int, +15 Sta, +9 Spi, +15 Nature Resistance, +150 healing, +50 spell damage | World drop, binds when equipped. Auction House 195g [T5 fan-itemdb 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Head | Living Crown | +18 Int, +14 Spi, +73 healing, +25 spell damage | Leatherworking, binds when equipped. Auction House 284g 99s [T5 fan-itemdb 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Leather [T2 wago 2027-01-01 b:1.60.1.71619] |
| Neck | Animated Chain Necklace | +8 Sta, +7 Spi, +33 healing, +11 spell damage | Ramstein the Gorger, Stratholme, 10.9% |
| Shoulders | Premier Linkmail Pauldrons | +19 Sta, +9 Int, +6 Spi, +15 healing, +5 spell damage | Blazik Fireclaw, Horde PvP vendor: 6,350 honor and 10 Arathi Basin Marks of Honor. Mail [T2 wago 2027-01-01 b:1.60.1.71619] |
| Back | Hide of the Wild | +10 Int, +8 Sta, +42 healing, +14 spell damage | Leatherworking, binds when equipped. Auction House 165g [T5 fan-itemdb 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Chest | Red Dragonscale Breastplate | +57 healing, +19 spell damage, +20 Fire Resistance | Leatherworking [T2 in-game 2026-12-31]. Mail [T2 wago 2027-01-01 b:1.60.1.71619] |
| Wrist | Loomguard Armbraces | +6 Sta, +7 Int, 3 mp5, +29 healing, +10 spell damage | Kirtonos the Herald, Scholomance. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Hands | Hands of the Exalted Herald | +13 Int, +12 Spi, +31 healing, +10 spell damage | Princess Moira Bronzebeard, Blackrock Depths, 22.1%. Cloth |
| Waist | Sash of Mercy | +14 Sta, +12 Spi, +53 healing, +18 spell damage | World drop, binds when equipped. Auction House 400g, usual price about 250g [T5 fan-itemdb 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Leather [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Legs | Padre's Trousers | +20 Int, 7 mp5, +37 healing, +12 spell damage | Illyanna Ravenoak, Dire Maul West. Cloth |
| Feet | Premier Linkmail Walkers | +17 Sta, +10 Int, +15 healing, +5 spell damage, Ghost Wolf is 15% faster | Blazik Fireclaw, Horde PvP vendor: 7,500 honor and 10 Darkspear Islands Marks of Honor. Mail [T2 wago 2027-01-01 b:1.60.1.71619] |
| Ring 1 | Fordring's Seal | +5 Sta, +6 Int, +37 healing, +12 spell damage | Quest: In Dreams, Western Plaguelands. One reward only; Mark of Fordring is the other |
| Ring 2 | Band of Mending | +7 Sta, +7 Int, +6 Spi, +31 healing, +10 spell damage | Sothos and Jarien's Heirlooms, Stratholme, 20.5% |
| Trinket 1 | Serenity Field | +21 healing, +7 spell damage. Use: +72 Spi for 15 sec, 6 min cooldown | Pix Xizzix, Booty Bay: 125 Reals |
| Trinket 2 | Second Wind | +15 healing, +5 spell damage. Use: restores 63 mana a second for 10 sec, doubled in Mountainous areas, 15 min cooldown | Golem Lord Argelmach, Blackrock Depths, 22.0% |
| Relic | Totem of Sustaining | Water Shield has 1 more charge | Zone drop, Scholomance [T5 fan-wowheadguide 2026-12-31] [T2 in-game 2026-12-31] |

- **Healing from this set:** see Whole-set check. The two Premier Linkmail pieces together give +29 healing and +15 spell power, counted as +44 healing.
- **Honor:** the vendor's price is read from Wowhead's vendor data as 6,350 and 7,500 of the PvP currency plus ten battleground marks each. Confirm at the vendor before grinding for it.
- **Band of Mending:** in Classic the Sothos and Jarien fight is summoned with the Tier 0.5 brazier. Not rechecked for Forever.
- **Relic:** the guides' first pick, Polished Driftwood Icon, binds when picked up and is made by Enchanting, so only an Enchanter can have it. Totem of Sustaining is Wowhead's second pick.

## Whole-set check (31 Dec 2026)
Run: `python scripts/bis_check.py --profile data/bis/shaman-restoration-60.json`. Healing is added over the fourteen scored slots; weapon, trinkets and relic are not scored with weights.

- **The listed targets add to 497 healing** over those fourteen slots, set bonus included. With the staff (150), Serenity Field (21) and Second Wind (15) that is 683 from gear before enchants.
- **The best set the checker finds is 8 higher**: Legplates of the Chromatic Defier (44) over Padre's Trousers (37), and Mooncloth Shoulders with Verdant Footpads (75) over the two Premier Linkmail pieces (74). That is inside the tie band, and the Legplates need a Chromatic Carapace, so the guides' picks stay as the targets.
- **On the mana weights four slots change:** neck (Jeweled Amulet of Cainwyn), chest (Tunic of The Five Thunders), shoulders (Mantle of The Five Thunders) and feet (Greaves of The Five Thunders). All four are on Method's lists and in the debates table.
- **Without PvP:** Mooncloth Shoulders with Verdant Footpads give 75 healing over shoulders and feet against 74 for the two Premier Linkmail pieces, and Living Shoulders with Verdant Footpads give 69. Both are ties. The honor pieces carry 36 Stamina; Mooncloth Shoulders carry 9 and the Footpads none.
- **Chest:** Red Dragonscale Breastplate has the most healing of the three chest options (57 against 40 and 37) and nothing else. Wowhead calls it as good as Robes of the Exalted.
- **Thin slots:** back and wrist have two candidates each, so no third choice is given for them.

## Published guides (read 31 Dec 2026)
All three were opened on the page: Wowhead (Woah, updated 27 Dec) [T5 fan-wowheadguide 2026-12-31], Icy Veins (Seksixeny, updated 28 Dec; read in a member's browser) [T5 fan-icyveins 2026-12-31] and Method (Finduz, last updated 3 Dec, before the raids opened) [T5 fan-method 2026-12-31]. Method prints two tables, "BiS gear" and "Pre-raid BiS"; neither has a raid drop on it. Both are shown, the BiS table first.

| Slot | Wowhead | Icy Veins | Method |
|---|---|---|---|
| Weapon | Gift of the Elven Magi and Lei of the Lifegiver; Glowing Brightwood Staff as the two-hander | Gift of the Elven Magi and Lei of the Lifegiver | Gift of the Elven Magi and Lei of the Lifegiver; pre-raid table Penelope's Rose as the off-hand |
| Head | Living Crown | Living Crown | Living Crown; pre-raid table Crown of The Five Thunders |
| Neck | Animated Chain Necklace | Animated Chain Necklace | Jeweled Amulet of Cainwyn; pre-raid table Tempest Talisman |
| Shoulders | Premier Linkmail Pauldrons | Premier Linkmail Pauldrons | Mantle of The Five Thunders |
| Back | Hide of the Wild | Hide of the Wild | Hide of the Wild; pre-raid table Drape of Recovery |
| Chest | Robes of the Exalted; Red Dragonscale Breastplate "just as good" | Robes of the Exalted | Tunic of The Five Thunders |
| Wrist | Loomguard Armbraces | Loomguard Armbraces | Bracers of The Five Thunders; pre-raid table Loomguard Armbraces |
| Hands | Hands of the Exalted Herald | Hands of the Exalted Herald | Grasp of The Five Thunders |
| Waist | Sash of Mercy | Sash of Mercy | Sash of The Five Thunders |
| Legs | Padre's Trousers | Padre's Trousers | Legplates of the Chromatic Defier; pre-raid table Padre's Trousers |
| Feet | Premier Linkmail Walkers | Premier Linkmail Walkers | Greaves of The Five Thunders |
| Rings | Fordring's Seal, Band of Mending | Fordring's Seal, Band of Mending | Fordring's Seal, Band of Mending |
| Trinkets | Serenity Field, Second Wind | Serenity Field, Second Wind | Serenity Field, Burst of Knowledge |
| Relic | Polished Driftwood Icon, then Totem of Sustaining, then Tidal Totem | Polished Driftwood Icon | Totem of Tides |

- Icy Veins also prints a cheaper list: Bad Hat, Wisdom of the Timbermaw, Mooncloth Shoulders, Drape of Recovery, Ogreseer Tower Boots, Blessed Band of Light and Penelope's Rose in place of the harder pieces.
- Wowhead's raid list for Phase 1: Circlet of Preserved Moments, Umbrinoth's Heart, Final Bloom Spaulders, Shroud of Vitality, Gloomhide Chestguard, Shackles of Lost Sisters, Hands of the Ancestors, Belt of Restorative Gales, Chaps of Faded Reverie, Footpads of the Sisterhood, Astraea's Promise, Warden's Signet of Resolve, Serenity Field, Second Wind, Gallowsbough.
- The raid list, with every boss and drop chance, is in `knowledge/gear/shaman-restoration-60-raid.md`.

### Where there is a debate: every option and the case for it
Printed by `python scripts/bis_check.py --profile data/bis/shaman-restoration-60.json --debates-table`; the cases are kept in the profile.

## Stand-ins and other options
| Slot | Item | Stats | Where |
|---|---|---|---|
| Weapon | Gift of the Elven Magi (dagger) | +6 Sta, +10 Int, +7 Spi, +135 healing, +45 spell damage | Stratholme |
| Weapon | Lei of the Lifegiver (off-hand) | +11 Sta, 5 mp5, +37 healing, +12 spell damage | Alterac Valley, Frostwolf Clan Exalted |
| Weapon | Penelope's Rose (off-hand) | +11 Int, +10 Spi, +22 healing, +7 spell damage | Kirtonos the Herald, Scholomance [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Head | Crown of The Five Thunders | +16 Sta, +17 Int, +16 Spi, 1% crit, +33 healing, +11 spell damage | Tier 0.5 part 4, healing version. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Head | Bad Hat | +17 Int, +17 Spi, +37 healing, +12 spell damage | Quest: Deadliest Catch, Azshara [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Cloth |
| Neck | Jeweled Amulet of Cainwyn | +18 Int, +10 Spi, +18 healing, +6 spell damage | World drop, binds when equipped. Auction House 205g, usual price about 170g [T5 fan-itemdb 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Neck | Tooth of Gnarr | +7 Sta, +11 Int, 3 mp5, +15 healing, +5 spell damage | General Drakkisath, Blackrock Spire [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Neck | Heart of the Fiend | +10 Sta, +10 Spi, +22 healing, +7 spell damage | Kirtonos the Herald, Scholomance [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Neck | Tempest Talisman | +6 Int, +6 Spi, 1% crit, +7 healing, +2 spell damage | Hydrospawn, Dire Maul East [T5 fan-method 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Shoulders | Mantle of The Five Thunders | +12 Sta, +13 Int, +12 Spi, +22 healing, +7 spell damage | Tier 0.5 part 3, healing version. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Shoulders | Mooncloth Shoulders | +9 Sta, +11 Spi, +37 healing, +13 spell damage | Tailoring, binds when equipped. Auction House 195g, one listed [T5 fan-itemdb 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Cloth |
| Shoulders | Living Shoulders | +8 Sta, +13 Spi, +3 Nature Resistance, +31 healing, +10 spell damage | Leatherworking, binds when equipped. Auction House 43g 99s [T5 fan-itemdb 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Leather [T2 wago 2027-01-01 b:1.60.1.71619] |
| Back | Drape of Recovery | +8 Sta, 4 mp5, +31 healing, +10 spell damage | Pix Xizzix, Booty Bay: 75 Reals [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Chest | Robes of the Exalted | +8 Int, +25 Spi, +40 healing, +13 spell damage | Baron Rivendare, Stratholme. Cloth |
| Chest | Tunic of The Five Thunders | +16 Sta, +16 Int, +15 Spi, 1% crit, +37 healing, +12 spell damage | Tier 0.5 part 4, healing version. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Wrist | Bracers of The Five Thunders | +9 Int, +8 Sta, +11 Spi, +18 healing, +6 spell damage | Tier 0.5 part 1, healing version [T2 in-game 2026-12-31]. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Hands | Grasp of The Five Thunders | +11 Int, +10 Sta, +18 Spi, +24 healing, +8 spell damage | Tier 0.5 part 2, healing version [T2 in-game 2026-12-31]. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Hands | Mender's Mail Gauntlets | +6 Sta, +9 Int, +9 Spi, +31 healing, +10 spell damage | Leatherworking [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Mail [T2 wago 2027-01-01 b:1.60.1.71619] |
| Waist | Sash of The Five Thunders | +13 Int, +12 Sta, +12 Spi, +18 healing, +6 spell damage, 0.5% crit | Tier 0.5 part 2, healing version [T2 in-game 2026-12-31]. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Waist | Wisdom of the Timbermaw | +14 Int, +9 Spi, +31 healing, +11 spell damage | Binds when equipped. Auction House 35g 97s [T5 fan-itemdb 2026-12-31]. Cloth [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Waist | Eyestalk Cord | +9 Sta, +18 Int, +31 healing, +10 spell damage | Immol'thar, Dire Maul [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Leather |
| Legs | Legplates of the Chromatic Defier | +14 Sta, +16 Int, +19 Spi, +5 Fire Resistance, +5 Nature Resistance, +5 Frost Resistance, +5 Shadow Resistance, +5 Arcane Resistance, +44 healing, +15 spell damage | Quest from Jeziba the Sculptor: 1 Chromatic Carapace, 10 Brilliant Chromatic Scales, 10 Blood of Heroes, 5 Skin of Shadow. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Legs | Leggings of The Five Thunders | +15 Sta, +16 Int, +18 Spi, +31 healing, +10 spell damage | Tier 0.5 part 3, healing version. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Legs | Red Dragonscale Leggings | +32 Int, +20 healing, +20 spell damage | Leatherworking [T2 in-game 2026-12-31]. Mail [T2 wago 2027-01-01 b:1.60.1.71619] |
| Feet | Greaves of The Five Thunders | +11 Sta, +13 Int, +20 Spi, 2 mp5, +20 healing, +7 spell damage | Tier 0.5 part 3, healing version. Mail [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Feet | Verdant Footpads | 5 mp5, +38 healing, +12 spell damage | Stonespine, Stratholme, 30.6%. Leather |
| Feet | Ogreseer Tower Boots | +13 Int, +13 Spi, +26 healing, +9 spell damage | Spirestone Lord Magus, Blackrock Spire [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Cloth |
| Ring | Blessed Band of Light | +10 Sta, +8 Spi, +31 healing, +10 spell damage | Pix Xizzix, Booty Bay: 75 Reals |
| Ring | Rosewine Circle | 6 mp5, +24 healing, +8 spell damage | Urok Doomhowl, Blackrock Spire [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Ring | Channeler's Ring | +14 Int, +9 healing, +9 spell damage, 1% hit | Pix Xizzix, Booty Bay: 75 Reals [T2 in-game 2026-12-31] |
| Trinket | Dormant Heart of the Mountain | Chance: casting Healing Wave in combat gives +40 healing and +13 spell damage for 15 sec; the client gives a 100% chance and no cooldown | Enchanting, binds when picked up. Requires level 50. The formula needs Enchanting 265; the item itself lists no skill to wear [T2 wago 2026-12-31 b:1.60.1.71619]. Last of Wowhead's listed trinkets [T5 fan-wowheadguide 2026-12-31] |
| Trinket | Burst of Knowledge | 8 mp5. Use: spells cost 150 less mana for 10 sec, 6 min cooldown | Ambassador Flamelash, Blackrock Depths |
| Trinket | Enamored Water Spirit | 4 mp5, +15 Frost Resistance. Use: summons a Mana Spring Totem for 24 sec that restores 41 mana every 2 sec, 10 min cooldown | Quest: Da Voodoo [T5 fan-wowheadguide 2026-12-31] [T2 in-game 2026-12-31] |
| Trinket | Royal Seal of Eldre'Thalas | +15 Nature Resistance, +18 healing, +18 spell damage | Dire Maul class quest |
| Trinket | Briarwood Reed | +15 healing, +15 spell damage, doubled in Marsh and Swamp areas | Jed Runewatcher, Blackrock Spire [T5 fan-wowheadguide 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |
| Relic | Polished Driftwood Icon | 8% of mana regeneration continues while casting | Enchanting, binds when picked up. Requires level 20. The formula needs Enchanting 130; the item itself lists no skill to wear [T2 wago 2026-12-31 b:1.60.1.71619] |
| Relic | Totem of Urgency | Lesser Healing Wave has 4% more crit | Enchanting, binds when equipped, so it can be bought. Epic, requires level 60. On neither guide's list; not priced [T2 wago 2026-12-31 b:1.60.1.71619] |
| Relic | Tidal Totem | Healing Wave costs 5% less mana | Pix Xizzix, Booty Bay: 50 Reals |
| Relic | Totem of Tides | Riptide costs 5% less mana | Isalien, Dire Maul East [T5 fan-method 2026-12-31] [T2 wowhead-forever 2026-12-31 b:1.60.1.71619] |

- **Tier 0.5 healing versions.** Wowhead lists Mantle, Greaves and Leggings of The Five Thunders as the contents of "Relief's Boots, Legs, and Shoulders Set" and as sold by Mokvar in Orgrimmar; the price item did not resolve. Check with Mokvar how a second version of a finished part is bought.
- **Set bonuses** with the healing pieces, from Blizzard's armory page: 2 pieces +8 all resistances; 3 pieces 8 mana per 5 sec; 4 pieces Chance: +65 spell damage and healing for 10 sec; 5 pieces Chance: 5% when struck to disarm the attacker; 6 pieces +23 spell damage and healing [T2 in-game 2026-12-30].
- **Jeweled Amulet of Cainwyn** and **Sash of Mercy** are listed on the Auction House well above their usual price; wait for a cheaper listing.

## Raid upgrades (Phase 1)
Four pieces for quick reference. The full raid list, with every boss and drop chance, is in `knowledge/gear/shaman-restoration-60-raid.md`.

| Slot | Raid piece | Tooltip | From |
|---|---|---|---|
| Weapon | Gallowsbough (2H staff) | +24 Sta, +32 Int, 1.5% crit, +184 healing, +61 spell damage | Khalith the Dreadspinner, Barrow Deeps |
| Neck | Umbrinoth's Heart | +12 Sta, +10 Int, +11 Spi, +40 healing, +13 spell damage | Not read |
| Hands | Hands of the Ancestors | +16 Int, +16 Spi, +53 healing, +18 spell damage. Leather | Elder Tangleclaw, Barrow Deeps. Leather [T2 wowhead-forever 2027-01-01 b:1.60.1.71619] |
| Ring | Warden's Signet of Resolve | +10 Sta, +15 Spi, +39 healing, +13 spell damage | The Watchers, Exalted |

## Talents
- **0/10/41** is Icy Veins' standard raid build (Seksixeny, 4 Nov 2026) [T5 fan-icyveins 2026-12-31]. Enhancement 10: Thundering Strikes 5, Ancestral Knowledge 5. Restoration 41: Improved Healing Wave 5, Tidal Focus 5, Mindfulness 3, Ancestral Healing 3, Healing Focus 3, Water Shield 1, Tidal Mastery 5, Restorative Totems 5, Mana Tide Totem 1, Healing Way 3, Nature's Swiftness 1, Purification 5, Riptide 1.
- Its flexible points: out of Ancestral Knowledge into Natural Grace and Improved Reincarnation, or into Totemic Focus.
- The Wowhead and Method talent pages were not read, so "standard" here means Icy Veins only.

## Enchants
Effects are from the client's spell table [T2 wago 2026-12-31 b:1.60.1.71619] and Wowhead's spell and item tooltips [T2 wowhead-forever 2026-12-31 b:1.60.1.71619]. Costs are the materials at the cheapest Auction House listing, US Normal Horde, Gold Capped [T5 fan-itemdb 2026-12-31]; the enchanter's tip is extra. Which enchant the guides use is in the Note column [T5 fan-wowheadguide 2026-12-31] [T5 fan-icyveins 2026-12-31]. An item holds one enchant: an armor kit and an Arcanum replace each other.

| Slot | Enchant | Effect | Materials | Cost | Note |
|---|---|---|---|---|---|
| Two-hand weapon | Mighty Healing Power | +100 healing, +34 spell damage | 4 Fel Crystal, 6 Greater Eternal Essence, 4 Azerothium Bar, 4 Stranglevine, 4 Nexus Crystal, 4 Torbernite | About 326g (goldcap.gg) | Both guides. Formula: Beneris, The Barrens, 240 Merchant's Favor, binds when picked up |
| Wrist | Healing Power | +24 healing, +8 spell damage | 2 Large Brilliant Shard, 20 Illusion Dust, 4 Greater Eternal Essence, 6 Living Essence | 63g 36s | Both guides |
| Wrist | Lesser Healing Power | +16 healing, +6 spell damage | 2 Lesser Mystic Essence | 16s | Wowhead's pick to save gold |
| Wrist | Mana Regeneration | 4 mana per 5 sec | Not read | Not priced | Mana option; no guide lists it |
| Neck | Healing Power | +11 healing, +4 spell damage | 3 Greater Nether Essence, 2 Large Radiant Shard, 4 Dream Dust, 4 Pyrite, 4 Rosecap | 9g 13s | Both guides |
| Chest | Major Intellect | +10 Int | 3 Greater Eternal Essence, 1 Small Brilliant Shard | 10g 59s | Icy Veins |
| Chest | Greater Stats | +4 all stats | 4 Large Brilliant Shard, 15 Illusion Dust, 10 Greater Eternal Essence | 45g 72s | Wowhead |
| Chest, hands, legs, feet | Mystic Rugged Armor Kit | +6 healing, +6 spell damage, +40 armor | Leatherworking; item level 35 and up | 6g 99s each | Both guides for hands. Wowhead names it as the healing swap for the chest |
| Head, legs | Arcanum of Focus | +8 healing, +8 spell damage | Libram of Focus, 1 Pristine Black Diamond, 4 Large Brilliant Shard, 2 Skin of Shadow, handed to Lorekeeper Lydros in Dire Maul | 44g 51s plus the two skins, which bind when picked up | Wowhead. Binds when picked up |
| Head, legs | Arcanum of Rapidity | 1% haste | Libram of Rapidity, 1 Pristine Black Diamond, 2 Large Brilliant Shard, 2 Blood of Heroes, handed to Lorekeeper Lydros | 38g 44s plus the Blood of Heroes, which binds when picked up | Icy Veins. Binds when picked up |
| Head, legs | Lesser Arcanum of Rumination | +150 mana | Libram of Rumination, 1 Black Diamond, Black Blood of the Tormented, Gizzard Gum, and a 30g fee | About 30g; the Blood and the Gum were not on the Auction House | Mana option; no guide lists it |
| Feet | Speed | 8% movement speed | Not read | Not priced | Both guides |
| Back | Greater Resistance, or Lesser Shadow Resistance | Resistances only | Not read | Not priced | Wowhead, Icy Veins. No healing |
| One-hand weapon | Insight | Chance: Spirit +100% for 10 sec | Not read | Not priced | Both guides, for Gift of the Elven Magi |

- **What can be bought for the Arcanums** [T2 wago 2027-01-01 b:1.60.1.71619]: both Librams, Pristine Black Diamond and Large Brilliant Shard do not bind. **Skin of Shadow and Blood of Heroes bind when picked up**, so they must be farmed. Skin of Shadow, all in Scholomance [T2 wowhead-forever 2027-01-01 b:1.60.1.71619]: Risen Bonewarder 35.0%, Risen Construct 32.7%, Lady Illucia Barov 17.4%, The Ravenian and Lorekeeper Polkelt 16.5%, Instructor Malicia 16.4%. Libram of Focus drops from Dire Maul creatures at about 2 to 3.5% [T2 wowhead-forever 2027-01-01 b:1.60.1.71619].
- Gold Capped on 1 Jan, US Normal Horde [T5 fan-itemdb 2027-01-01]: Libram of Focus 7g 50s (97 listed), Libram of Rapidity 13g, Pristine Black Diamond 23g 69s (market 12g 16s), Large Brilliant Shard 2g 11s. Arcanum of Focus without the skins: 39g 63s.
- Pristine Black Diamond was listed at 26g 98s against a usual price of about 12g, so both Arcanums should cost about 15g less on a normal day.
- The client also holds Enchant Gloves - Healing Power (+35 healing, +12 spell damage) and Enchant Weapon - Healing Power (+55 healing, +19 spell damage) [T2 wago 2026-12-31 b:1.60.1.71619]. No guide lists either, and whether the formulas can be had in Phase 1 was not checked.
- A Mystic Thick Armor Kit costs 55s; its effect was not read.

## Consumables
Wowhead's list [T5 fan-wowheadguide 2026-12-31]: Major Mana Potion, Dark or Demonic Rune, Flask of Distilled Wisdom, Greater Mageblood Elixir, Lesser Mana Oil. Effects and prices not checked here.

## Mana
A healer has no hit cap; mana is the limit instead.
- From talents: Tidal Focus cuts healing costs by 10%, and Mana Tide Totem and Water Shield are in the build.
- From gear while three Five Thunders pieces are worn: 8 mana per 5 sec.
- Mana trinkets: Second Wind (**Use**), Burst of Knowledge (**Use**), Enamored Water Spirit (**Use**). Serenity Field's **Use** adds Spirit.
- The pieces the mana weights prefer are in the Whole-set check above.
