# Where things stand (1 Dec 2026)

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
- wapt_2026.txt: all 12 WAPT events (P rows), with 8 hole-by-hole cards so far.
  - Still to pull: Grapevine (wapt2613, 2 courses), Michigan (wapt2614), Illinois R1 (wapt266), Colorado (wapt268), Heritage (wapt2611), and all 12 WAPT leaderboards (full fields).
  - WAPT is on BlueGolf behind a "confirm you are human" check. It needs Sawyer's Chrome (Allow JavaScript from Apple Events) with the check done. After that, `fetch()` from the BlueGolf tab works.
  - The leaderboard table layout differs from IJGA: column 1 is not the player name, so look at the header/rows before parsing.
  - The WAPT P rows replace the 12 `man-2026-wapt-*` rows in manual_events.csv. Those rows have week-based dates and no scores.

## Decisions from Sawyer (see review.csv)
- 2022 Grandover: hers. North Greenville: not hers. Bryan National 2021: 228.
- WAPT 2026: hers. 2025 U.S. Women's Open at Erin Hills: not hers.
- 2019 Women's Western stroke play: 153. WAGR's 82-80 is wrong, so apply an override when building.
- 2022 Women's Western Round of 16: 4&2.
- Open question (review item 13): Portland 2025 Monday qualifier. Sawyer said she won it; the LPGA notes say 3rd plus a sponsor invite.

## Not found / blocked
- AJGA hole-by-hole is blocked for everyone. Leaderboards before 2019 are not on ajga.org. Sawyer is getting AJGA himself.
- Golfstat broad tid scans are refused by the safety check. Find tids through a school's "Final Results" link instead.
- lpga.com's Portland round-2 card is a copy of round 1 (adds to 75, not 72). The same bug affects Carolina's field file `raw/field/2025-lpga-port.json.gz`; fixing that needs Sawyer's approval.
- Still to find:
  - Callaway / IMG Junior Worlds (before 2016; Sawyer confirms she played).
  - NXXT events. The results host is not yet known.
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
  - USA red/white/navy, uncropped photo (photo_original.jpg in the cloud workspace; re-upload if lost).
  - Hide the ES language toggle and the national-team section.
  - Move Olympics low on the page. It needs a USA olympics.json.
  - The "Caroline vs Sawyer" tab stays hidden until rounds exist.
- Caroline's workflow: check out carolina-scoreboard into engine/, copy scripts/ and site/ in, run the build, then deploy Pages.
