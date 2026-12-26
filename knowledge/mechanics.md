# WoW Forever — Combat and resource mechanics (cross-class)

Data as of: 2026-12-26 b:1.60.1.71619 (staff posts read through 21 Dec 2026; client tables of the 22 Dec build)
Provenance: [T1 blizz-forum 2026-10-02] and the tags on each line. This file holds rules that are not talents and not racials: resource generation, weapon skill, hit and crit, threat. Server-side formulas cannot be datamined, so player measurements are allowed here at tier 5 **only** when the line says Blizzard has not confirmed them; a tier 1–2 source replaces them. Added after wargame drill 02 (`docs/wargame/drill-02-questions.md`, root cause R2): the Warrior Rage change had no file to live in.
Source: Blizzard staff posts in `data/forum/staff-posts.json`; the launch-client tables for anything the tables can show; player forum threads for measured formulas (tier 5, leads only).

## Hit and crit
- Hit and crit are unified across spell, melee and ranged in Forever [T1 blizz-deepdive 2026-09-12] (`racials.md`). One hit stat, one crit stat; a melee racial crit bonus applies to spells and vice versa.
- Classic baseline, not confirmed for Forever: 8% melee miss against a level-63 boss (9% dual-wield extra), 16% spell miss cap; treat these as assumptions and say so.
- Working caps against a level 63 boss, from guides and sims, not confirmed by Blizzard: 8% melee and ranged hit, 17% spell hit (the sources used here give 17, not the Classic 16), 27% for dual-wield plain swings, about 6.5% Expertise from behind and 14% from the front [T5 fan-wowhandbook 2026-12-26]. Details by spec: `gear/stat-priorities-60.md`.
- Who uses which hit roll: Paladin Judgements are Ranged attacks and use ranged hit chance, except Judgement of Command, which is a melee attack and triggers on-hit effects [T1 blizz-forum 2026-11-12] [T1 blizz-forum 2026-11-14]. Hunter pets take their hit chance from the Hunter's ranged hit chance [T1 blizz-forum 2026-12-09]. Hit is one stat in Forever, so this decides what can proc from them more than how much hit is needed.

## Weapon skill
- The weapon-skill racials (Orc axes, Human swords and maces, Dwarf guns, Troll bows) are gone; their replacements give crit or hit without a weapon condition [T1 blizz-deepdive 2026-09-12; T2 wago 2026-11-04 b:1.60.1.70790] (`racials.md`).
- Weapon skill exists and rises with use. Two hotfix notes say so in passing: "Sap no longer has a chance to increase your weapon skill" [T1 blizz-forum 2026-12-01], and Bloody Claws of Attack "now correctly add +1 Fist/Unarmed Weapon skill" [T1 blizz-forum 2026-11-12].
- Still open: whether low weapon skill changes miss and glancing-blow chance the way it did in Classic. No staff post addresses it and the tables cannot show it. Members report a freshly trained weapon missing more; that is consistent with Classic behaviour but is not a measurement. Check in game: Skills tab, weapon line, "x / 5×level".
- Shaman weapon skills in the launch client: one-hand and two-hand axes, one-hand and two-hand maces, daggers, fist weapons, staves, shields; no swords or polearms [T2 wago 2026-11-06 b:1.60.1.70790]. Dual Wield: spell 674 has a SkillLineAbility row on the Shaman skill line, but no talent, trigger or level grant was found in b:1.60.1.70790 or b:1.60.1.70862 and no trainer has been seen offering it; the new passive 1300344 is granted to no class. Treat Shaman dual wield as unavailable until someone sees it on a trainer in game (unconfirmed) [T2 wago 2026-11-04 b:1.60.1.70790; T2 wago 2026-11-07 b:1.60.1.70862]. Weapon masters: Orgrimmar (Hanashi, Sayoc) two-handed axes; Thunder Bluff (Ansekhwa) two-handed maces; Undercity (Archibald) two-handed swords and polearms, 1 gold at level 20 [T2 in-game 2026-09-23 b:1.60.1.69913] (`systems-legacy-servers-dates.md`, `gear/paladin-ret-20.md`).

## Health, Stamina and absorbs
- Since 1 Dec 2026 Stamina gives 15 health per point (was 10) for every point above the first 20. Bandages, food and healing potions, including rejuvenation potions, restore 25% more health; drinks restore 25% more mana. Blizzard's estimate: about 25% more health for a leveling character and about 35% at level 60 in dungeon or Honor gear. The stated purpose is less burst lethality in PvP [T1 blizz-forum 2026-12-01].
- To match, enemies in level 50+ dungeons deal 10% more damage and all outdoor world enemies deal 20% more; lower-level dungeons were not changed [T1 blizz-forum 2026-12-01].
- Follow-up on 8 Dec: Healthstones, Whipper Root Tuber, Night Dragon's Breath and similar heals up 25%; several absorb trinkets up 25%; Lesser Arcanum of Constitution's health up 50%; Hunter and Warlock pet base health and health scaling up 25% [T1 blizz-forum 2026-12-09].
- Low-rank absorbs and Drain Life were raised on 11 Dec for leveling; the max ranks did not change (`talents-mage.md`, `talents-priest.md`, `talents-warlock.md`) [T1 blizz-forum 2026-12-12].

## Rage (Warrior and Druid)
- Critical strikes generate 100% additional Rage (was 75%) [T1 blizz-forum 2026-10-02] (Kaivax, "Warrior updates in today's Beta build"). Druid: Rage from crits 100% (was 75%) [T1 blizz-forum 2026-10-08] (`talents-druid.md`).
- Unbridled Wrath no longer grants twice as much Rage to two-handed weapons [T1 blizz-forum 2026-10-02].
- Windfury Totem's extra attacks now generate Rage (16 Nov hotfix) [T1 blizz-forum 2026-11-17].
- Rage from damage taken: three bugs fixed in the 8 Oct build (health-based calculation that penalised Stamina, crit and crushing multipliers, absorbs). Blizzard now balances Rage from damage taken around 20–40% armour by level, not the 50% a tank has, so questing Warriors and Druids gain more [T1 blizz-forum 2026-10-08].
- **Unconfirmed, player-measured:** Rage from dealing damage is normalized to weapon speed, not damage dealt: about 3.46 Rage per second with any one-hand weapon and 4.5 with any two-hand weapon, i.e. 7–9 Rage per one-hand swing and 14–17 per two-hand swing; weapon damage, Attack Power and Strength do not change Rage income [T5 forum-player 2026-09-20] (https://us.forums.blizzard.com/en/wow/t/warrior-rage-normalization-auto-attack-crits-dont-generate-extra-rage/2355684). The same thread's claim that crits give no extra Rage is superseded by the 2 Oct staff post above. No staff post states the formula.
- Consequence for gear advice, if the report holds: a higher-damage weapon gives more threat and damage, not more Rage; crit chance and getting hit are what raise Rage income.

## Threat
- Bear and Dire Bear Form threat bonus 50% (was 30%) [T1 blizz-forum 2026-10-08] (`talents-druid.md`).
- Warrior Defensive Stance threat bonus 80% (was 30%; Classic 30%) [T1 blizz-forum 2026-11-03]; in the client tables from b:1.60.1.70862 [T2 wago 2026-11-07 b:1.60.1.70862]. Defiance 7/13/20%. Blood Craze and Gore Drinker self-heals generate no threat [T1 blizz-forum 2026-11-03] (`talents-warrior.md`).
- Sunder Armor threat values corrected on all ranks, with a small increase to threat from Attack Power [T1 blizz-forum 2026-09-24] (`talents-warrior.md`).
- Shaman Spirit Weapons: −30% threat without Rockbiter, +30% with it [T2 wago 2026-11-04 b:1.60.1.70790] (`talents-shaman.md`).
- Paladin Righteous Fury raises all threat by 80% (was 33%) since 7 Dec; Improved Righteous Fury cuts damage taken by 4 / 8 / 12% [T1 blizz-forum 2026-12-08; T2 wago 2026-12-26 b:1.60.1.71619] (`talents-paladin.md`).
- Druid bear threat multipliers since 7 Dec: Maul 1.2 (was 1.75), Lacerate weapon damage 1.5 (was 3.33), Lacerate damage over time 2.3 (was 3.33), Primal Bite 2.1 (was 3). Lacerate's damage per stack doubled at the same time [T1 blizz-forum 2026-12-08] (`talents-druid.md`).
- Classic baseline for everything else (healing threat split across enemies, threat wipes, tank modifiers): not confirmed for Forever.

## Pets
- Announced 6 Nov 2026 for a 10 Nov hotfix: Hunter pets and Warlock Voidwalkers tank worse than intended; Blizzard will raise their stats to match Classic Era effectiveness [T1 blizz-forum 2026-11-06] (Kaivax, "Class Tuning Incoming - November 10"). Voidwalker base health +about 40 at all levels in the 6 Nov hotfixes [T1 blizz-forum 2026-11-06].
- That tuning is live. 10 Nov: Hunter pets had wrongly been at 150% of normal health and were set to 115%; Warlock Imp, Voidwalker, Incubus and Succubus base health up about 15% [T1 blizz-forum 2026-11-11].
- 25 Nov: Hunter and Warlock pets had 0% critical strike chance on melee basic attacks, fixed [T1 blizz-forum 2026-11-25].
- 8 Dec: all Hunter and Warlock pet base health and health scaling up 25% (the Stamina change); pet auto-attack damage down 20%, which removes an unintended increase; Mend Pet and Health Funnel heal 25% more [T1 blizz-forum 2026-12-09].

## Procs, diminishing returns and Windfury Totem
- Stuns against creatures, and creature stuns against players, now have diminishing returns; they had none (13 Nov) [T1 blizz-forum 2026-11-14].
- "A few spells and abilities were causing more weapon procs than intended", fixed 23 Nov; Blizzard did not name them [T1 blizz-forum 2026-11-24]. Iceblade Hacker, Warblade of Caer Darrow, Dreadfrost Saber and the Defias Enforcer's Garb bonus no longer trigger from non-damaging attacks or twice from Execute [T1 blizz-forum 2026-12-09].
- Weapon imbues and weapon totems work at the same time, so Windfury Weapon and Windfury Totem can both trigger on one attack (10 Nov) [T1 blizz-forum 2026-11-11].
- Windfury Totem: every melee ability can trigger it, but not off-hand strikes such as those of Whirlwind or Mutilate [T1 blizz-forum 2026-11-14]. Its attacks respect armor and have an internal cooldown (length not stated); Mutilate, Execute, Shield Slam, Shield Bash and Shieldworn Holy Strikes no longer get extra or wrong attempts [T1 blizz-forum 2026-11-17]. The extra attack gets the totem's attack power bonus [T1 blizz-forum 2026-12-01].
- The Revelation weapon enchant rolls once per wave of an area spell, not once per target, and no longer covers the whole of a channelled spell [T1 blizz-forum 2026-11-25].

## World buffs
- World buffs no longer fall off when you change areas, but they still fall off when you enter a raid instance (23 Nov) [T1 blizz-forum 2026-11-24]. Dire Maul Tribute buffs no longer persist through death [T1 blizz-forum 2026-12-04]; Might of Stormwind and Warchief's Blessing always cancel on death [T1 blizz-forum 2026-11-18].
- Fengus' Ferocity was granting twice the intended Spell Power and Darkmoon Faire buffs twice the intended power; both fixed 23 Nov [T1 blizz-forum 2026-11-24].
- Since 9 Dec, Warchief's Blessing, Might of Stormwind and Rallying Cry of the Dragonslayer reach players in every capital city (Orgrimmar, Undercity, Thunder Bluff, Stormwind, Ironforge, Darnassus). Warchief's Blessing and Might of Stormwind no longer reach Durotar, The Barrens, Elwynn Forest, Westfall or Redridge Mountains. Darkmoon Faire decks work from the same day [T1 blizz-forum 2026-12-09].
- Camping buffs are not removed by a similar buff since 18 Dec: the camping buff gives 0 while the other buff is up and resumes when it ends. Any rank of Blessing of Wisdom zeroes a Mana Well buff for as long as it lasts [T1 blizz-forum 2026-12-19].
