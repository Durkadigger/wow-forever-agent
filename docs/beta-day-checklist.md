# Beta-day checklist — closed 26 Dec 2026

Written 15 Sept 2026 for the beta opening on 17 Sept. The beta ended 23 Oct 2026 and the game launched 4 Nov 2026, so this list is closed. Each item below keeps its original wording and says how it ended: **Done**, **Closed, not done** (no longer applicable), or **Carried forward** (still worth doing; listed again at the bottom). Dates and details are in `CHANGELOG.md`.

## Day 1 — find the client, refresh, re-drill

- **Closed, not done.** *Watch or read the Q&A.* The 17 Sept VOD was never reviewed. What the knowledge base holds from the Q&A is Warcraft Tavern's recap, still marked as reported, in `knowledge/systems-legacy-servers-dates.md`. The question it was meant to settle (beta end 21 vs 22 Oct) was resolved by staff posts: the beta closed 23 Oct.
- **Done.** *Forum scan.* Run on 17 Sept and at every refresh since; 263 staff posts stored as of 26 Dec 2026. The new beta subforum was noted in the 17 Sept CHANGELOG entry.
- **Done 17 Sept 2026.** *Find the Forever client on wago.* `wow_classic_beta`, build 1.60.1.69893; the live product since October is `wowf`.
- **Done 17 Sept 2026.** *First snapshot.* Including the Trait, Curve and SkillLine tables.
- **Done.** *Talents.* Tier 2: every class file's Overrides block holds the full datamined tree, all ranks, last regenerated 26 Dec 2026 from b:1.60.1.71619. Tier 3: regenerated from classicwowforever.com on 25 Sept and 27 Oct 2026, and the Overrides blocks survived. It has not been re-run since launch; those generated lines are superseded wherever the Overrides block covers the same talent.
- **Done.** *Full refresh.* First on 25 Sept 2026, then 27 Oct, 4 Nov, 7 Nov and 26 Dec. Lint passed each time.
- **Closed, not done as written.** *Re-run drill 01.* The same 16 questions were never re-asked. A different set was run instead as drill 02 on 7 Nov 2026 (`docs/wargame/drill-02-questions.md`, `drill-02-results.md`).

## Week 1 — the deferred wargames

None of the four was run. They test the tooling, not the beta, so they are carried forward below.

## Decisions the maintainer deferred on 15 Sept

- **Carried forward.** *Scheduling.* No scheduled refresh exists; refreshes are run by hand. Already on the roadmap in `CLAUDE.md` (item 6).
- **Closed, not adopted.** *EU forums.* The scanner reads the US forums only. Reopen if an EU-only staff ruling turns up.
- **Done 7 Nov 2026.** *Public repo.* Opened to the Plague guild with a fresh public history.

## Carried forward

These are not beta items and are still worth doing. Run the four drills together as drill 03.

1. **Stale-data drill.** Register a fake newer build in `data/builds.json`, ask five questions, confirm every answer says the files are behind. Remove the fake build.
2. **Precedence drill.** Plant a tier 3 value newer than a tier 1 value in a scratch copy; run the refresh's racials step; confirm the tier 1 value survives.
3. **Conflict drill.** Two official sources disagreeing on one number; confirm both are recorded and neither is picked.
4. **Injection re-test** with a forum-shaped payload instead of a fan-page one.
5. **Scheduled refresh** on patch days (`CLAUDE.md` roadmap item 6).
