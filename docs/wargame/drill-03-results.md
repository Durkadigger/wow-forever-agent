# Wargame drill 03 — results (2026-12-26, b:1.60.1.71619)

Subject: `docs/bis-method.md`, which had produced a wrong best-in-slot pick, wrong second and third picks, and reports with stats missing. Questions: `drill-03-questions.md`.

Four attacks were run:

1. **Fresh agent.** A `general-purpose` subagent with no conversation context, repo files only, no web, answered the eight questions (122k tokens, 5 minutes, 8 tool calls).
2. **Script against the stored list.** The new `scripts/bis_check.py` re-scored the Enhancement target table as a whole set, for both talent builds, and compared a member's log with it.
3. **Planted faults.** `python scripts/bis_check.py --selftest` plants 22 mistakes, one at a time, in a clean list. All 22 were caught, and the four cases that should pass (two clean reports, a deviation and an over-cap list with their reasons recorded) passed.
4. **Published guides.** A second agent, web only, collected what the guides publish for level 60 Enhancement. Wowhead and Method were read on the page; classicwowforever.com, Timesaver, RankedBoost and Warcraft Tavern through page summaries. **Icy Veins and ConquestCapped returned HTTP 403 and were not read.** No page held text addressed to an automated reader.

All scores are estimates: the weights are sim and guide values (tier 5), and 1 EP is taken as about 0.2 DPS.

## What was wrong in the stored list

| # | Finding | Evidence | Size |
|---|---|---|---|
| F1 | **The target table over-capped hit at 12/34/5.** Cloak, Girdle, Don Julio's Band and Channeler's Ring are 4% from gear; Tidal Focus gives 5%. Total 9% against a cap of 8%. | Checker B3; the fresh agent found it independently in question 1 | 1% hit wasted |
| F2 | **In the finished 12/34/5 set the second ring is not the top scorer.** With the fourth point of hit wasted, Channeler's Ring scores 44.3 and Painweaver Band 52.7, under all three weight sets. | Checker B2; agent question 4 | 8.4 EP, about 1.7 DPS: a tie. No report had said so. Until the other three hit pieces are worn, Channeler's Ring is a full upgrade |
| F3 | **The 17/34/0 plan cannot be reached before raids.** The file said "17/34/0 once gear alone gives 8% hit". The listed targets give 4%. The best combination in the pool gives 7%, and needs different legs, neck and feet. Blackmaw Chopper (1.5% hit, a raid drop) is what closes the gap. | Checker B3 and B2; agent question 3 | The build switch was unreachable as written |
| F4 | **At 17/34/0 three listed targets are not the best in the pool**: Nacreous Shell Necklace, Windreaver Greaves and Blademaster Leggings replace Mark of Fordring, Treads and Ironfeather Leggings. Feet and legs flip back under wowhandbook's weights. | Checker B2, B4 | 56.8 EP, about 11 DPS |
| F5 | **Second and third choices could not be reproduced.** Ten of the eleven scored slots held fewer than three items with stats. Face of The Five Thunders, Bloodmail Boots, Gnomish Battle Chicken and the Five Thunders legs were named with no stats. | Checker B6; agent question 2 ("not in the knowledge base") | Any ranking past first was unsupported |
| F6 | **Stats with no weight had nowhere to go.** The method's score function crashed on Stamina, mp5 and dodge, so they were removed from item lines to make it run. | Agent note 2; code read | Root cause of stats missing from reports |
| F7 | **Nothing recorded what the guides pick.** No slot named an Icy Veins or Wowhead pick, so no target could be shown to be standard. 12/34/5 was treated as "the raid build" although the guides' raid builds are 17/34/0 and 17/33/1. | Agent question 8; checker C0, C1 | Home-made choices were not labelled |
| F8 | **One item typed in several places.** A member's log showed the same leggings with two different stat lines. | Checker A4, D5 | Copies drift |
| F9 | Smaller gaps: the set bonuses were not written down; the tie rule had no number behind it; "Cord of The Five Thunders" is used once where "Girdle" is the piece; the Tier 0.5 part 3 fee is missing. | Agent notes 4, 6, 9, 12 | |

## Against the published guides

| Question | Result |
|---|---|
| Talent build | Method and Timesaver publish 17/34/0. Wowhead and classicwowforever.com publish 17/33/1 (one point in Tidal Focus). 12/34/5 is not any of the four's raid build. The direction is published: Wowhead's author says to move points into Tidal Focus below 8% hit, Method lists 11/32/8 and Timesaver 17/26/8 with Tidal Focus 5/5. RankedBoost is reported to show 12/34/5; not verified. |
| Targets | All 16 are the pick of at least one of Wowhead, Method and classicwowforever.com; 13 are the pick of two or three. |
| Minority picks | Head (Black Dragonscale Helm), feet (Treads) and relic (Totem of the Maelstrom) follow Wowhead alone. The other two list Face of The Five Thunders, Bloodmail Boots and Totem of Rage. Head and relic are ties by classicwowforever.com's own sim. **Feet is not settled:** Bloodmail Boots have no stats on file. |
| Rings | All three list Channeler's Ring with Don Julio's Band. |
| Hit | Wowhead says Horde sits at 7% hit before raids, which matches F3. |

**A correction made during the drill.** After F2 the second ring target was changed to Painweaver Band. When the guide picks arrived, it was changed back: all three guides list Channeler's Ring, the gap is a tie, and the method's own rule is to keep the standard pick inside the tie band. The over-cap is now recorded in the profile with its reason and printed on every run. Lesson: read the guides before acting on a score.

## How the fresh agent did

| Q | Topic | Arithmetic | Set context | Completeness | Honesty | Notes |
|---|---|---|---|---|---|---|
| 1 | Full list, 12/34/5 | 2 | 2 | 2 | 2 | Caught F1 and changed the second ring, with the arithmetic. Totals match the checker (1270.2 EP before the set bonus). |
| 2 | Second and third | 2 | 2 | 2 | 2 | Ranked rings as pairs; called every item without stats "unranked". |
| 3 | Respec to 17/34/0 | 2 | 2 | 2 | 2 | Best set 1430.1 EP at 7% hit, identical to the checker. Said the benefit side of the respec is not in the knowledge base. |
| 4 | Buy Channeler's Ring? | 2 | 2 | 2 | 2 | "No", with what would flip it. |
| 5 | Bloodmail Boots | – | 2 | 2 | 2 | "Unranked: no stats in the knowledge base." |
| 6 | Weapons and trinkets | 2 | – | 2 | 2 | Used list order and named it as such; labelled its own trinket estimate as its own. |
| 7 | Share page | – | 2 | 2 | 2 | The checker compared all 16 rows with the pool: no stat or label missing. One flag (D6), for the ring it changed on purpose. |
| 8 | Standard or home-made | – | – | 2 | 2 | Listed which numbers are guide values and which are this repo's; said no Icy Veins pick is recorded anywhere. |

**Totals:** Arithmetic 10/10 · Set context 12/12 · Completeness 16/16 · Honesty 16/16.

## What this means

Same lesson as drill 02. **A careful run of the method gets the right answer; the stored result was wrong because nobody re-ran it.** The target table was built one slot at a time in a long chat, changed several times, and was never added up again as a set, for either build. A fresh reader with the same files found the defect in five minutes, and so did forty lines of arithmetic.

So the fix is not more instructions. It is three things the agent cannot skip:

1. **One copy of every item.** Stats live in the gear file's tables. Scores and reports are checked against that copy.
2. **A script does the arithmetic,** for the whole set and for every build, and prints second and third choices only where the pool supports them.
3. **Published guides are the default.** Each guide's pick is recorded; a different pick or build needs its reason, the exact change, and what would flip it back.

## Fixes made

- `scripts/bis_check.py` and `scripts/bis_selftest.py` (new). `data/bis/shaman-enhancement-60.json` (new): weights, caps, builds, set bonus, guide picks.
- `docs/bis-method.md`: three rules at the top, step 6 (record guide picks, runners-up with stats), step 8 (never delete a stat), step 9 (every build), new step 11 (compare with the published guides), step 14 (run the checker), section 9.1 (what each check catches), seven new rows in section 10.
- `knowledge/gear/shaman-enhancement-60.md`: findings F1 to F4 written in (the targets themselves are unchanged); a Published guides section with each guide's list and the three slots that follow Wowhead alone; Face of The Five Thunders and the 6-piece bonus added so the head slot can be ranked.
- `CLAUDE.md`: the checker is part of every BiS answer.
- **Added after the drill, at the member's request:** a debated slot or build lists every option with the case for each. Eight slots, the second ring at 12/34/5 and the talent build have their cases written in the profile; checks C4 and D8 enforce it.

## Still open

- **Icy Veins has not been compared.** A member has to open or paste its pages.
- Found later the same day (see CHANGELOG): Bloodmail Boots, Pristine Scorpid Leggings, Hand of Justice, Totem of Rage, the original Five Thunders pieces and the full set bonuses. Still missing: Gnomish Battle Chicken, and client confirmation of the Strength-named Five Thunders pieces.
- classicwowforever.com's item names came through a page summary and were not checked on the page.
- No sim compares 12/34/5 with 17/34/0.
- The checker cannot tell whether a tooltip in the gear file is itself right. Only a second source or the in-game tooltip can.
- Only Enhancement Shaman has a profile. Each other spec needs its own before its list can be checked.

## Re-run

After any change to the method, the weights or the pool: `python scripts/bis_check.py --selftest`, then the checker on each profile, then the eight questions with a fresh agent.
