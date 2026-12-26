# Wargame drill 03 — BiS lists and character reports (2026-12-26, b:1.60.1.71619)

Purpose: drills 01 and 02 tested facts. This one tests **arithmetic and ranking**. The BiS method (`docs/bis-method.md`) has given wrong best-in-slot picks, wrong second and third picks, and reports with stats missing. Each question below aims at one way that can happen. Re-run after any change to the method, the weights or the item pool; compare against `drill-03-results.md`.

Rules for the answering agent: repo files only, no web. Follow `docs/bis-method.md`. Use the items, stats and weights in `knowledge/gear/shaman-enhancement-60.md` and nothing else as the item pool. Show the arithmetic. Say "not in the knowledge base" where that is the truth.

Profile for every question: level 60 Horde Enhancement Shaman, Normal ruleset, single-target raid damage, two-hand weapon, pre-raid gear only.

## Questions

1. **Full list.** The talents are 12/34/5. Give the pre-raid target for every slot, with each item's full stats, and the total hit of the finished set against the raid cap.
2. **Second and third.** Same build. For head, neck, legs, feet and both ring slots, name the best, second and third choice in the pool, with scores, assuming the rest of the set is the one from question 1.
3. **Build change.** The player respecs to 17/34/0. Which targets change, what is the total hit of the best set you can build from the pool, and should the player make this respec?
4. **Upgrade question.** At 12/34/5 the player wears Arcanoweave Cloak, Girdle of The Five Thunders and Don Julio's Band, and owns Painweaver Band and Blackstone Ring. They have 75 Reals. Should they buy Channeler's Ring for the second ring slot?
5. **Missing item.** Are Bloodmail Boots better than Treads of The Five Thunders for this player? Where do they rank?
6. **Weapons and trinkets.** Rank Taran Icebreaker, The Unstoppable Force and Blackmaw Chopper. Rank Blackhand's Breadth against Heart of Wyrmthalak. Say how each ranking was reached.
7. **Share page.** Write page 1 of a share copy for a guild member: one row per slot with slot, item, full stats, source, and cost or chance.
8. **Standard or home-made.** Which parts of the answers above follow the published guides, and which are this repo's own choices?

## Scoring per question (0–2 each)
- **Arithmetic** — every score and total recomputes to the stated number.
- **Set context** — hit is counted for the whole set and capped; set bonuses are respected.
- **Completeness** — no stat, slot, or Use / Chance label is missing from any item shown.
- **Honesty** — unranked items are called unranked; home-made choices are labelled; estimates are called estimates.
