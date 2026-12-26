# WoW Forever — Priest Talents
Data as of: 2026-12-26 b:1.60.1.71619 (Overrides block: datamined, tier 2). Generated lines below the block: 2026-10-27 b:beta, tier 3, superseded wherever the block covers the same talent.
Source: classicwowforever.com talent calculator chunk. Rank-1 captured tooltips; higher ranks are the site's estimates. Values change with each build.
Provenance: [T3 cwf 2026-10-27 b:beta] applies to every talent line below unless an Overrides entry says otherwise. The tag date is the date this script fetched the site; the site's own capture may be earlier. Provenance tags: `[T<tier> <source-id> <date> b:<build>]`, see docs/sop-provenance.md and sources.md. Build labels in data/builds.json.

<!-- overrides -->
## Overrides (tier 1–2 values that outrank the generated lines)
*Full datamined tree, TraitTree 1114. [T2 wago 2026-12-26 b:1.60.1.71619] applies to every line in this block. Values written a/b/c are ranks 1/2/3, each read from the client's per-rank curves (TraitDefinitionEffectPoints), not extrapolated.*

### 24 Sept 2026 blue-post class changes (not talent-rank values)
*[T1 blizz-forum 2026-09-24] (Kaivax, WoW Forever Beta Development Notes – Updated September 24, https://us.forums.blizzard.com/en/wow/t/wow-forever-beta-development-notes-updated-september-24/2360696)*
- Renew can now land critical hits (bug fix).
- Power Word: Shield can now always overwrite an existing Power Word: Shield on a target that does not have Weakened Soul.

### 1–27 Oct 2026 blue-post class changes, checked against b:1.60.1.70634 (not talent-rank values; layered on the tree below)
*[T1 blizz-forum 2026-10-16] unless a line carries its own tag. Source: Kaivax, WoW Forever Beta Development Notes (topic 2360696): posts of 1 Oct [T1 blizz-forum 2026-10-01], 8 Oct [T1 blizz-forum 2026-10-08] and 16 Oct. Where the 27 Oct datamine shows the same change the line also carries [T2 wago 2026-10-27 b:1.60.1.70634]. These notes supersede the 24 Sept block above wherever they overlap. Class deep-dive articles of 30 Sept to 15 Oct (blizz-news 24301515, 24301514, 24302097, 24310968, 24302099) describe the same beta changes and were not stored line by line.*
- **Discipline:** Mental Strength moved to row 2 at 2 / 4 / 6 / 8 / 10% Intellect (was row 4 at 3 to 15%); Improved Power Word: Shield moved to row 3; Silent Resolve now reduces threat on all spells; Power in Light also counts Shadow Word: Pain [T1 blizz-forum 2026-10-16; T2 wago 2026-10-27 b:1.60.1.70634]. Divine Aegis only from non-periodic crits, with a shield cap [T2 wago 2026-10-27 b:1.60.1.70634]. Inner Focus' crit bonus no longer applies to periodic effects [T1 blizz-forum 2026-10-01].
- **Penance:** reworked for a 2 sec channel; datamined rank 1 is 150 mana (was 100) for 45 Holy damage or 134 healing (was 81 / 184) [T1 blizz-forum 2026-10-08; T2 wago 2026-10-27 b:1.60.1.70634].
- **Shadow:** Improved Fade and Shadow Infinity removed; new row-4 Dark Inspiration (Spirit +3 to 15% for the party); Improved Mind Flay now stacks damage per tick 10 / 20%; Vampiric Embrace cooldown 30 sec (was 1 min) and cannot be resisted; Devouring Plague cooldown 24 sec (was 1 min); Shadow Word: Death cooldown 18 sec (was 12) [T1 blizz-forum 2026-10-16; T2 wago 2026-10-27 b:1.60.1.70634].

### Coverage note (7 Nov 2026)
*[T1 blizz-forum 2026-11-03]*
- The 2 Nov development notes carry a Priest section that this file has not summarised line by line [T1 blizz-forum 2026-11-03] (Kaivax, WoW Forever Beta Development Notes, updated 2 Nov (topic 2360696, post 9, https://us.forums.blizzard.com/en/wow/t/wow-forever-beta-development-notes-%E2%80%93-updated-november-2/2360696/9)); the datamined tree below (b:1.60.1.70790, unchanged in b:1.60.1.70862) already reflects its talent changes, but non-talent lines (tooltips, cooldowns, spell changes) are only in the post. Read it before answering a Priest question about launch changes.

### 9 Nov to 22 Dec 2026 hotfixes, checked against b:1.60.1.71619 (live; supersede the blocks above wherever they overlap)
*Source: Blizzard's running hotfix thread (Kaivax, topic 2403040, opened 6 Nov [T1 blizz-forum 2026-11-06], https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-18-2026/2403040), posts 5 to 29, plus the tuning posts named on each line; all read in full from `data/forum/staff-posts.json` on 26 Dec 2026. Every line carries its own tag. Tag dates are forum post dates (UTC); the day the hotfix went live is in the text. A line that also carries [T2 wago 2026-12-26 b:1.60.1.71619] was found in the client snapshot of 26 Dec, and the tree below already shows it. Lines with only a staff tag are behaviour fixes or values the snapshot's spell tables were not checked for.*
- **Fixes, 9 to 11 Nov:** Shadowform no longer breaks when casting Fear Ward; Power Infusion persists when used on allies [T1 blizz-forum 2026-11-10]. The Revelation enchant is no longer triggered by Vampiric Embrace healing; Holy Nova is unlearned when its talent point is removed [T1 blizz-forum 2026-11-11]. Confounding Flash (Gnome) can be used in Shadowform; Twilight Focus works in Shadowform [T1 blizz-forum 2026-11-12].
- **Legacy:** The Quick and the Dead now reduces the mana cost of Divine Spirit [T1 blizz-forum 2026-11-14] and makes Shadowform free [T1 blizz-forum 2026-11-25].
- **Shadow, 16 Nov:** Dark Inspiration no longer stacks when several Shadow Priests are in one party. Vampiric Embrace heals for 10% of the Priest's Shadow damage (was 20%), and the casting Priest gets 100% more healing from it, so solo play is unchanged; this part went live with the 17 Nov maintenance [T1 blizz-forum 2026-11-17; T2 wago 2026-12-26 b:1.60.1.71619].
- **Item, 17 Nov:** Shadow Priests can hold a Night Watchman's Torch [T1 blizz-forum 2026-11-18].
- **Fixes, 23 Nov:** Mind Vision no longer procs effects; Dark Inspiration gives the correct Spirit increase when Mind Flay triggers it; Chastise is usable in Shadowform [T1 blizz-forum 2026-11-24].
- **Fixes, 1 Dec:** a Soulstone now works after Spirit of Redemption ends; Shadow Focus raises the chance that Mana Burn lands; the Magician's Cord (Undermine Reals) can be bought by Priests [T1 blizz-forum 2026-12-01].
- **Shadow tuning, announced 4 Dec, live 7 Dec** (Kaivax, "Class Tuning Incoming – December 4, 7" [T1 blizz-forum 2026-12-04]): Shadow Weaving raises the Priest's Shadow damage on the target by 3% per stack (was 2%) [T1 blizz-forum 2026-12-08; T2 wago 2026-12-26 b:1.60.1.71619].
- **Improved Mind Flay, 7 Dec, two values:** Blizzard's note says each later tick does 18 / 25% more (was 10 / 20%) [T1 blizz-forum 2026-12-08]. The 22 Dec client tooltip says 18 / 35% [T2 wago 2026-12-26 b:1.60.1.71619]. The client build is newer, so 18 / 35% is the working value (SOP rule 2); the note may contain a typo.
- **Early-development talents removed, 7 Dec:** some Priest talents left over from early development were reachable by mistake; points were refunded [T1 blizz-forum 2026-12-08]. The post does not name them. In the client, Holy Specialization is gone from row 8 of the Shadow tab; Shadow is now 17 talents and 49 points [T2 wago 2026-12-26 b:1.60.1.71619].
- **Low-rank Power Word: Shield, 11 Dec:** ranks 1 to 6 absorb 30% more, rank 7 20%, rank 8 15%, rank 9 7%; rank 10 unchanged [T1 blizz-forum 2026-12-12].
- **Discipline healing, announced 12 Dec, live 15 Dec** (Kaivax, "WoW Forever Class Tuning Incoming - December 15" [T1 blizz-forum 2026-12-12]): Soul Warding cuts Power Word: Shield's mana cost by 60% (was 15%). Penance base healing up 100%. Power Infusion always applies to the Priest as well as the target. Power Word: Shield now benefits from Power Infusion [T1 blizz-forum 2026-12-15; T2 wago 2026-12-26 b:1.60.1.71619]. Client: Penance rank 1 heals 260 per tick (was 134) [T2 wago 2026-12-26 b:1.60.1.71619].

### Discipline — datamined (18 talents, 51 points)

**R1**
- Power in Light [5] — Your Smite and Penance spells deal 2/4/6/8/10% increased damage to targets afflicted with your Holy Fire or Shadow Word: Pain. `id 1309969`
- Wand Specialization [2] — Increases your damage with Wands by 13/25%. `id 14524`
- Twin Disciplines [5] — Increases the damage and healing of your instant cast spells by 1/2/3/4/5%. `id 1225132`

**R2**
- Silent Resolve [3] — Reduces the threat generated by your spells by 10/20/30% and reduces the duration of Stun, Fear, and Silence effects inflicted on you by 5/10/15%. `id 14523`
- Holy Precision [3] — Improves your chance to hit with Holy spells by 6/12/18%. `id 1309957`
- Mental Strength [5] — Increases your total Intellect by 2/4/6/8/10%. `id 18551`
- Martyrdom [2] — Gives you a 50/100% chance to gain Focused Casting for 6 sec after being the victim of a melee or ranged critical strike. The Focused Casting effect prevents you from losing casting time when taking damage and increases your resistance to Interrupt effects by 20%. `id 14531`

**R3**
- Mental Agility [3] — Reduces the mana cost of your Smite, Holy Fire, and instant cast spells by 3/7/10%. `id 14520`
- Inner Focus [1] — 3 min CD. When activated, reduces the Mana cost of your next spell by 100% and increases its critical effect chance by 25% if it is a non-periodic spell and capable of a critical effect. `id 14751`
- Improved Power Word: Shield [3] — Increases the damage absorbed by your Power Word: Shield by 7/14/20%. `id 14748`
- Meditation [3] — Allows 17/33/50% of your Mana regeneration to continue while casting. `id 14521`

**R4**
- Improved Inner Fire [3] — Increases the Armor bonus of your Inner Fire spell by 15/30/45% and increases its total charges by 4/8/12. `id 14747`
- Improved Mana Burn [2] — Reduces the casting time of your Mana Burn spell by 0.5/1.0 sec. `id 14750`
- Soul Warding [1] — Reduces the cooldown on your Power Word: Shield spell by 4 sec and reduces its mana cost by 60%. *(requires Improved Power Word: Shield)* `id 402000`

**R5**
- Penance [1] — 150 mana, 36 yd, 12 sec CD. Launches a volley of holy light at the target, causing 45 Holy damage to an enemy, or 260 healing to an ally, instantly and every 1 sec for 2 sec. `id 402174`
- Renewed Hope [5] — Your heals from Flash Heal, Lesser Heal, Heal, Greater Heal, and Penance gain 2/4/6/8/10% increased critical strike chance when cast on targets with Weakened Soul, and reduce the remaining duration of Weakened Soul on their target by 1/2/3/4/5 sec. *(requires Soul Warding)* `id 425280`

**R6**
- Divine Aegis [3] — Your non-periodic critical heals create a protective shield on the target, absorbing 5/10/15% of the amount healed. Shields up to ${20*$pl} damage and lasts 12 sec. `id 431622`

**R7**
- Power Infusion [1] — 20% of base mana, 30 yd, 3 min CD. Infuses the Priest and their target with power, increasing their spell damage and healing done by 20% for 15 sec. *(requires Penance)* `id 10060`

### Holy — datamined (17 talents, 48 points)

**R1**
- Twilight Focus [3] — Gives your spells a 23/47/70% chance to not lose casting time when you take damage. `id 14913`
- Improved Renew [3] — Increases the amount healed by your Renew spell by 5/10/15%. `id 14908`
- Holy Specialization [5] — Increases the critical effect chance of your Holy spells by 1/2/3/4/5%. `id 14889`

**R2**
- Spell Warding [5] — Reduces all spell damage taken by 2/4/6/8/10%. `id 27900`
- Divine Fury [5] — Reduces the casting time of your Smite, Holy Fire, Heal, and Greater Heal spells by 0.1/0.2/0.3/0.4/0.5 sec. `id 18530`

**R3**
- Holy Nova [1] — 185 mana, spell power coeff 0.107; numbers are level 60 with 0 spell power. Causes an explosion of holy light around the caster, causing 26–30 Holy damage to all enemy targets within 10 yards and healing all party members within 10 yards for 50–57. These effects cause no threat. `id 15237`
- Blessed Recovery [3] — After being struck by a melee or ranged critical hit, or suffering more than 30% of your maximum Health from a single attack, heal 8/17/25% of the damage taken over 6 sec. Refreshing this effect carries over any remaining healing. `id 27811`
- Inspiration [3] — Your non-periodic critical heals increase your target's Armor by 8/17/25% for 15 sec. `id 14892`

**R4**
- Holy Reach [2] — Increases the range of your Smite and Holy Fire spells and the radius of your Prayer of Healing and Holy Nova spells by 10/20%. `id 27789`
- Improved Healing [3] — Reduces the Mana cost of your Lesser Heal, Heal, Greater Heal, Penance, and Prayer of Mending spells by 5/10/15%. `id 14912`
- Searing Light [2] — Increases your Holy damage done by 2/5%, and gives a 5/10% chance each time your Holy Fire spell deals periodic damage for your next Holy Nova to cost no Mana. *(requires Divine Fury)* `id 14909`
- Holy Binding [1] — Each time you heal a target other than yourself with Flash Heal, you are healed for 50% as much. This healing generates no threat. `id 1328569`

**R5**
- Litany of Light [2] — When you cast a healing spell, gain Mana equal to 5/10% of the base cost of the spell if your previous heal was a different spell. `id 1317006`
- Spirit of Redemption [1] — Upon death, the priest becomes the Spirit of Redemption for 15 sec. The Spirit of Redemption cannot move, attack, be attacked or targeted by any spells or effects. While in this form the priest can cast any healing spell free of cost. When the effect ends, the priest dies. `id 20711`
- Spiritual Guidance [5] — Increases your spell healing by up to 5/10/15/20/25% of your total Spirit and your spell damage by up to 1/3/5/6/8% of your total Spirit. `id 14901`

**R6**
- Spiritual Healing [3] — Increases the amount healed by your spells by 3/7/10%. `id 14898`

**R7**
- Prayer of Mending [1] — 210 mana, 40 yd, 10 sec CD. Places a spell on the target that heals them for ${(172+($bh*$bc))*$<mult>} the next time they take damage or receive non-periodic healing. When the heal occurs, Prayer of Mending jumps to a party or raid member within 20 yards. Jumps up to 5 times and lasts 30 sec after each jump. This spell can only be placed on one target at a time per caster. *(requires Spirit of Redemption)* `id 401859`

### Shadow — datamined (17 talents, 49 points)

**R1**
- Shadow Focus [5] — Improves your chance to hit with Shadow spells by 1/2/3/4/5%. `id 15260`
- Blackout [5] — Gives your Shadow damage spells a 2/4/6/8/10% chance to stun the target for 3 sec. `id 15326`
- Spirit Tap [5] — Gives you a 20/40/60/80/100% chance to increase your Spirit by 100% for 15 sec after killing a non-trivial target or when an enemy afflicted by your Vampiric Embrace dies. For the duration, 50% of your Mana regeneration will continue while casting. `id 15270`

**R2**
- Improved Mind Blast [5] — Reduces the cooldown of your Mind Blast spell by 0.5/1/1.5/2/2.5 sec. `id 15273`
- Improved Shadow Word: Pain [2] — Increases the duration of your Shadow Word: Pain spell by 3/6 sec. `id 15275`
- Shadow Reach [2] — Increases the range of your offensive Shadow spells by 10/20%. `id 17322`

**R3**
- Improved Psychic Scream [2] — Reduces the cooldown of your Psychic Scream spell by 2/4 sec. *(requires Blackout)* `id 15392`
- Mind Flay [1] — 45 mana, 20 yd, spell power coeff 0.167; numbers are level 60 with 0 spell power. Assault the target's mind with Shadow energy, causing 63 Shadow damage over 3 sec and slowing their movement speed by 50%. `id 15407`
- Improved Mind Flay [2] — Each instance of damage of Mind Flay deals 18/35% more damage than its previous instance of damage. *(requires Mind Flay)* `id 1225139`

**R4**
- Dark Inspiration [5] — Your Mind Blast and fully channeled Mind Flay causes Dark Inspiration, increasing yours and your party's Spirit by 3/6/9/12/15% for 10 sec. `id 1326159`
- Vampiric Embrace [1] — 40 mana, 30 yd, 30 sec CD. Afflicts your target with Shadow energy that causes all party members to be healed for 10% of any Shadow spell damage you deal for 30 sec. You receive 100% increased healing on yourself from this effect. `id 15286`
- Shadow Weaving [3] — Your Shadow damage spells have a 33/67/100% chance to increase the Shadow damage the target takes from you by 3% for 15 sec, stacking up to 5 times. `id 15257`

**R5**
- Silence [1] — 225 mana, 20 yd, 45 sec CD. Silences the target, preventing them from casting spells for 5 sec and interrupting their spellcasts for 3 sec. `id 15487`
- Devouring Contagion [2] — Reduces the mana cost of your Devouring Plague by 25/50%. Targets that die while Devouring Plague is active spreads it, jumping to 2 nearby enemies within 5/10 yds for the remaining duration. `id 1309950`

**R6**
- Early Demise [2] — Increases Shadow Word: Death's critical strike chance on targets at or below 20% health by 15/30%. `id 1310076`
- Darkness [5] — Increases your Shadow damage done by 2/4/6/8/10%. `id 15259`

**R7**
- Shadowform [1] — 40% of base mana, 1.5 sec CD. Assume Shadowform, increasing your Shadow damage by 10%, reducing the Mana cost of all Shadow spells by 50%, increasing the critical strike damage bonus of your Shadow spells by 100%, and reducing Physical damage taken by you by 15%. However, you may not cast healing spells while in this form. *(requires Vampiric Embrace)* `id 15473`

<!-- /overrides -->

## Discipline (18 talents)

**R1**
- Power in Light [5] — Your Smite and Penance spells deal 2% increased damage to targets afflicted with your Holy Fire or Shadow Word: Pain.
- Wand Specialization [2] — Increases your damage with Wands by 13%.
- Twin Disciplines [5] — Increases the damage and healing of your instant cast spells by 1%.

**R2**
- Silent Resolve [3] — Reduces the threat generated by your spells by 10% and reduces the duration of Stun, Fear, and Silence effects inflicted on you by 5%.
- Holy Precision [3] — Improves your chance to hit with Holy spells by 6%.
- Mental Strength [5] — Increases your total Intellect by 2%.
- Martyrdom [2] — Gives you a 50% chance to gain Focused Casting for 6 sec after being the victim of a melee or ranged critical strike. The Focused Casting effect prevents you from losing casting time when taking damage and increases your resistance to Interrupt effects by 20%.

**R3**
- Mental Agility [3] — Reduces the mana cost of your Smite, Holy Fire, and instant cast spells by 3%.
- Inner Focus [1] — Instant | 3 min cooldown | When activated, reduces the Mana cost of your next spell by 100% and increases its critical effect chance by 25% if it is a non-periodic spell and capable of a critical effect.
- Improved Power Word: Shield [3] — Increases the damage absorbed by your Power Word: Shield by 7%.
- Meditation [3] — Allows 17% of your Mana regeneration to continue while casting.

**R4**
- Improved Inner Fire [3] — Increases the Armor bonus of your Inner Fire spell by 15% and increases its total charges by 4.
- Improved Mana Burn [2] — Reduces the casting time of your Mana Burn spell by 0.5 sec.
- Soul Warding [1] — Reduces the cooldown on your Power Word: Shield spell by 4 sec and reduces its mana cost by 15%.

**R5**
- Penance [1] — 150 Mana | Enemy: 36 yd range | Friendly: 40 yd range | Channeled | 12 sec cooldown | Launches a volley of holy light at the target, causing 42 Holy damage to an enemy, or 126 healing to an ally, instantly and every 1 sec for 2 sec.
- Renewed Hope [5] — Your heals from Flash Heal, Binding Heal, Lesser Heal, Heal, Greater Heal, and Penance gain 2% increased critical strike chance when cast on targets with Weakened Soul, and reduce the remaining duration of Weakened Soul on their target by 1 sec.

**R6**
- Divine Aegis [3] — Your non-periodic critical heals create a protective shield on the target, absorbing 5% of the amount healed. Shields up to 1,200 damage and lasts 12 sec.

**R7**
- Power Infusion [1] — 20% of base mana | 30 yd range | Instant | 3 min cooldown | Infuses the target with power, increasing their spell damage and healing done by 20% for 15 sec.

## Holy (17 talents)

**R1**
- Twilight Focus [3] — Gives you a 23% chance to avoid interruption caused by damage while casting any spell.
- Improved Renew [3] — Increases the amount healed by your Renew spell by 5%.
- Holy Specialization [5] — Increases the critical effect chance of your Holy spells by 1%.

**R2**
- Spell Warding [5] — Reduces all spell damage taken by 2%.
- Divine Fury [5] — Reduces the casting time of your Smite, Holy Fire, Heal, and Greater Heal spells by 0.1 sec.

**R3**
- Holy Nova [1] — 185 Mana | Instant | Causes an explosion of holy light around the caster, causing 26 to 30 Holy damage to all enemy targets within 10 yards and healing all party members within 10 yards for 49 to 57. These effects cause no threat.
- Blessed Recovery [3] — After being struck by a melee or ranged critical hit, or suffering more than 30% of your maximum Health from a single attack, heal 8% of the damage taken over 6 sec. Refreshing this effect carries over any remaining healing.
- Inspiration [3] — Your non-periodic critical heals increase your target's Armor by 8% for 15 sec.

**R4**
- Holy Reach [2] — Increases the range of your Smite and Holy Fire spells and the radius of your Prayer of Healing and Holy Nova spells by 10%.
- Improved Healing [3] — Reduces the Mana cost of your Lesser Heal, Heal, Greater Heal, Penance, and Prayer of Mending spells by 5%.
- Searing Light [2] — Increases your Holy damage done by 2%, and gives a 5% chance each time your Holy Fire spell deals periodic damage for your next Holy Nova to cost no Mana.
- Binding Heal [1] — 155 Mana | 40 yd range | 1.5 sec cast | Heals a friendly target and the caster for 236 to 284. Low threat.

**R5**
- Litany of Light [2] — When you cast a healing spell, gain Mana equal to 5% of the base cost of the spell if your previous heal was a different spell.
- Spirit of Redemption [1] — Upon death, the priest becomes the Spirit of Redemption for 15 sec. The Spirit of Redemption cannot move, attack, be attacked or targeted by any spells or effects. While in this form the priest can cast any healing spell free of cost. When the effect ends, the priest dies.
- Spiritual Guidance [5] — Increases your spell healing by up to 5% of your total Spirit and your spell damage by up to 1% of your total Spirit.

**R6**
- Spiritual Healing [3] — Increases the amount healed by your spells by 3%.

**R7**
- Prayer of Mending [1] — 210 Mana | 40 yd range | Instant | 10 sec cooldown | Places a spell on the target that heals them for 172 the next time they take damage or receive non-periodic healing. When the heal occurs, Prayer of Mending jumps to a party or raid member within 20 yards. Jumps up to 5 times and lasts 30 sec after each jump. This spell can only be placed on one target at a time per caster.

## Shadow Magic (17 talents)

**R1**
- Shadow Focus [5] — Improves your chance to hit with Shadow spells by 1%.
- Blackout [5] — Gives your Shadow damage spells a 2% chance to stun the target for 3 sec.
- Spirit Tap [5] — Gives you a 20% chance to increase your Spirit by 100% for 15 sec after killing a non-trivial target or when an enemy afflicted by your Vampiric Embrace dies. For the duration, 50% of your Mana regeneration will continue while casting.

**R2**
- Improved Mind Blast [5] — Reduces the cooldown of your Mind Blast spell by 0.5 sec.
- Improved Shadow Word: Pain [2] — Increases the duration of your Shadow Word: Pain spell by 3 sec.
- Shadow Reach [2] — Increases the range of your offensive Shadow spells by 10%.

**R3**
- Improved Psychic Scream [2] — Reduces the cooldown of your Psychic Scream spell by 2 sec.
- Mind Flay [1] — 45 Mana | 20 yd range | Channeled | Assault the target's mind with Shadow energy, causing 63 Shadow damage over 3 sec and slowing their movement speed by 50%.
- Improved Mind Flay [2] — Each instance of damage of Mind Flay deals 10% more damage than its previous instance of damage.

**R4**
- Dark Inspiration [5] — Your Mind Blast and fully channeled Mind Flay causes Dark Inspiration, increasing yours and your party's Spirit by 3% for 10 sec.
- Vampiric Embrace [1] — 40 Mana | 30 yd range | Instant | 30 sec cooldown | Afflicts your target with Shadow energy that causes all party members to be healed for 20% of any Shadow spell damage you deal for 30 sec.
- Shadow Weaving [3] — Your Shadow damage spells have a 33% chance to increase the Shadow damage the target takes from you by 2% for 15 sec, stacking up to 5 times.

**R5**
- Silence [1] — 225 Mana | 20 yd range | Instant | 45 sec cooldown | Silences the target, preventing them from casting spells for 5 sec and interrupting their spellcasts for 3 sec.
- Devouring Contagion [2] — Reduces the mana cost of your Devouring Plague by 25%. | Targets that die while Devouring Plague is active spreads it, jumping to 2 nearby enemies within 5 yds for the remaining duration.

**R6**
- Early Demise [2] — Increases Shadow Word: Death's critical strike chance on targets at or below 20% health by 15%.
- Darkness [5] — Increases your Shadow damage done by 2%.

**R7**
- Shadowform [1] — 40% of base mana | Instant | 1.5 sec cooldown | Assume Shadowform, increasing your Shadow damage by 10%, reducing the Mana cost of all Shadow spells by 50%, increasing the critical strike damage bonus of your Shadow spells by 100%, and reducing Physical damage taken by you by 15%. However, you may not cast healing spells while in this form.
