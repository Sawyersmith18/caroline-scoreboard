# Where things stand (2 Dec 2026)

## Data collected (all in raw/, checked and committed)
- WAGR 2016–25, Clippd (Indiana, all 23 events with cards), Golfstat (all 3 Wake Forest events with cards: Bryan National 2021, Grandover 2022, Nexus 2023).
- BlueGolf IJGA/MAJGT: 65 junior events, 46 cards, 53 full fields (bluegolf_ijga*.txt).
- manual_events.csv / manual_cards.txt:
  - IESA and IHSA results.
  - USGA: Girls' Junior 2017/2019, Four-Ball 2019 (with Beaudreau) and 2022 (with Mimi Rhodes); these are team scores.
  - Qualifiers: 2021 U.S. Women's Amateur at Oak Grove, 2024 U.S. Women's Open at Briarwood (with cards).
  - Drive, Chip and Putt: 2014 regional and 2015 finals (10th, 6 points).
  - State opens, LPGA Portland 2025.
  - LPGA Q-Series pre-qualifying: 2025 Texas, and 2026 Texas (T29, cards).
  - LET Q-School (Dec 2026, upcoming).
- fields_manual.txt: full fields for the 2026 pre-qualifier and Briarwood.
  - Format is `pos^name^hometown^r1^r2..^total`. Convert it to carolina-scoreboard's manual_fields.txt format (`name,pos,r1,r2;...`) when building.
- match_play.txt: IU dual matches, Women's Western 2017/2019/2020/2022, 2025 U.S. Women's Amateur Round of 64.
- wapt_2026.txt: all 12 WAPT events (P rows), 10 hole-by-hole cards (S rows), and round totals only for Grapevine and Michigan (X rows). wapt_2026_fields.txt holds all 12 leaderboards.
  - The WAPT P rows replace the 12 `man-2026-wapt-*` rows in manual_events.csv. Those rows have week-based dates and no scores.
- jwgc.txt: Junior World Golf Championships, Girls 11-12. 2014 Callaway T59 (86-87-79) and 2015 IMG Academy T60 (86-83-85), with full fields. Not in the 2013 or 2016 fields. Cards pending a human check.
- ilpga_iwo.txt: Illinois Women's Open at Mistwood. 2022 T4 (71-75) and 2024 T2 (69-73, tied with Carolina). Cards and fields for both. Not in the 2021, 2023 or 2025 fields.
- nxxt_2026.txt: NXXT Women's Pro Tour 2026. Alaqua T25, Lake Jovita WD, Bobby Jones WIN (205, -8), Lake Jovita South WIN (211). She is #1 on the POY points list (1,031). Fields for all 4. Cards pending a human check. The 2024/25 season was searched; she's not in it.
- BlueGolf access: these sites sit behind a "confirm you are human" check. It needs Sawyer's Chrome (Allow JavaScript from Apple Events) with the check done. After that, `fetch()` from the tab works. Scorecard pages sometimes need a second check. Leaderboard columns differ by site, so read the header row first.

## Decisions from Sawyer (see review.csv)
- 2022 Grandover: hers. North Greenville: not hers. Bryan National 2021: 228.
- WAPT 2026: hers. 2025 U.S. Women's Open at Erin Hills: not hers.
- 2019 Women's Western stroke play: 153. WAGR's 82-80 is wrong, so apply an override when building.
- 2022 Women's Western Round of 16: 4&2.
- Portland 2025: she got in; how doesn't matter (review item 13 closed). Note it as "Monday qualifier / sponsor invite".

## Not found / blocked
- AJGA hole-by-hole is blocked for everyone. Leaderboards before 2019 are not on ajga.org. Sawyer is getting AJGA himself.
- Golfstat broad tid scans are refused by the safety check. Find tids through a school's "Final Results" link instead.
- lpga.com's Portland round-2 card is a copy of round 1 (adds to 75, not 72). The same bug affects Carolina's field file `raw/field/2025-lpga-port.json.gz`; fixing that needs Sawyer's approval.
- Still to find:
  - Illinois State Amateur 2017/2021 match details.

## Build plan (approved; nothing merged or published without Sawyer's OK)
- In carolina-scoreboard, branch `shared-player-settings` (local only so far; started scripts/player.py).
  - Add `player.json` per player.
  - build_site.py applies `site.replace` / `site.hide` / `site.move` / `site.css`, and takes the photo from player.json.
  - Carolina has no player.json overlay, so her output stays byte-identical.
  - Baseline md5 of her dist/index.html at HEAD: 5048327d373a8938bd6d49e8b7b52d57. Her events.csv: 9e8c80c32c4f433f85e02184687b8bf8.
- Changes needed in build_data.py:
  - Make Carolina-only raw files optional.
  - Make match_play sources tolerant, since Caroline's are free text.
  - College team name by date: Wake Forest until 2023-08, Indiana after.
  - Read BlueGolf IJGA and WAPT files. Dedupe Chick Evans 2016 against WAGR.
  - Treat 9-hole rounds as score-only.
  - Eras: Junior / College / Pro. app.js has `const ERAS` hard-coded, so swap it with site.replace.
  - Category overrides: U.S. Women's Open 2024 is a Major; LPGA Q-Series pre-qualifiers are Q-School.
- Golfstat G header lines are needed in golfstat_cards_wf.txt for the date match:
  - 23487: Bryan Park, Brown Summit NC, Sep 26-28 2021.
  - 26838: Grandover Resort, Greensboro NC, Sep 26-27 2022.
  - 26749: Albany GC, Bahamas, Feb 13-15 2023.
- Caroline's site:
  - USA red/white/navy, uncropped photo (saved as site/img/caroline.jpg).
  - Hide the ES language toggle and the national-team section.
  - Move Olympics low on the page. It needs a USA olympics.json.
  - The "Caroline vs Sawyer" tab stays hidden until rounds exist.
- Caroline's workflow: check out carolina-scoreboard into engine/, copy scripts/ and site/ in, run the build, then deploy Pages.
