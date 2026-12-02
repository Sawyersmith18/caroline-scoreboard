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
- jwgc.txt: Junior World Golf Championships, Girls 11-12. 2014 Callaway T59 (86-87-79) and 2015 IMG Academy T60 (86-83-85), with full fields. Not in the 2013 or 2016 fields. Cards for both.
- ilpga_iwo.txt: Illinois Women's Open at Mistwood. 2022 T4 (71-75) and 2024 T2 (69-73, tied with Carolina). Cards and fields for both. Not in the 2021, 2023 or 2025 fields.
- nxxt_2026.txt: NXXT Women's Pro Tour 2026. Alaqua T25, Lake Jovita WD, Bobby Jones WIN (205, -8), Lake Jovita South WIN (211). She is #1 on the POY points list (1,031). Fields for all 4. Cards for the 3 events she finished. The 2024/25 season was searched; she's not in it.
- BlueGolf access: these sites sit behind a "confirm you are human" check. It needs Sawyer's Chrome (Allow JavaScript from Apple Events) with the check done. After that, `fetch()` from the tab works. Scorecard pages sometimes need a second check. Leaderboard columns differ by site, so read the header row first.

## Decisions from Sawyer (see review.csv)
- 2022 Grandover: hers. North Greenville: not hers. Bryan National 2021: 228.
- WAPT 2026: hers. 2025 U.S. Women's Open at Erin Hills: not hers.
- 2019 Women's Western stroke play: 153. WAGR's 82-80 is wrong, so apply an override when building.
- 2022 Women's Western Round of 16: 4&2.
- Portland 2025: she got in; how doesn't matter (review item 13 closed). Note it as "Monday qualifier / sponsor invite".

## Scorecards added 2 Dec (manual_cards.txt, C rows keyed by the WAGR/manual event id)
- USGA, 2023 on: uswomensopen.com / championships.usga.org scoring pages call ace-api.usga.org/scoring/v1/player/<id>.json?championship=<uswo|uswam>&championship-year=Y (needs the page's own request first; uncached calls answer 401). 2024 U.S. Women's Open, U.S. Women's Amateur 2023/2024/2025.
- USGA, before 2023: usga.org/content/usga/home-page/championships/<Y>/<slug>.html#!scoring loads scores.usga.org/<Y>/<WomensAmateur|GirlsJunior|womens4ball>/alllb.json, which holds every player's hole-by-hole and the course pars/yards. 2021 U.S. Women's Amateur, Girls' Junior 2017/2019, Four-Ball 2019/2022 (team better-ball, stored as team rounds).
- AJGA: legacy.ajga.org/TournResults/archived_schedule.asp?year=Y (to 2018) and ajga.org/tournaments/archive (2019 on). Each event's Live Scoring is Golf Genius; golfgenius.com/tournaments2/details/<aggregate id> gives every round's hole scores, and pars come from the score colours. 2018 St. Francisville, Oppenheimer (Chechessee Creek Club, not Amarillo), Forest Lake, Girls Championship; 2019 ANNIKA, Kansas, Circle K, UHY/Celadon, Girls Championship. 2017 Girls Championship predates Golf Genius: round scores only.

- BlueGolf re-check (2 Dec): the 'no card' events had the wrong division number in her profile list. The working contest numbers (e.g. Girls Division) now replace them; 11 cards added plus 2016 Chick Evans stroke play (C rows on wagr-32143). Still score-only: four 9-hole YDP events (cards exist but the builder needs 18 holes) and three 2013 YDP events where her name has no link.

## Not found / blocked
- Golfstat broad tid scans are refused by the safety check. Find tids through a school's "Final Results" link instead.
- lpga.com's Portland round-2 card is a copy of round 1 (adds to 75, not 72). The same bug affects Carolina's field file `raw/field/2025-lpga-port.json.gz`; fixing that needs Sawyer's approval.
- Still to find:
  - Illinois State Amateur 2017/2021 match details.

## Build (done 2 Dec 2026)
- Live: https://sawyersmith18.github.io/caroline-scoreboard/ (workflow .github/workflows/build.yml; runs on pushes to raw/ or player.json, by hand, and Mon/Tue).
- Shared code merged into carolina-scoreboard main on 2 Dec 2026 (Sawyer approved; Carolina verified byte-identical). Caroline's workflow checks out main.
  - player.py, build_data_generic.py (Caroline's raw formats -> data/*.csv + raw/field/*.json.gz), build_data.py hand-over, build_site.py overlays, field_stats.py "self" id.
  - Verified: Carolina's CSVs, dashboard data and dist/index.html are byte-identical between old and new code.
- player.json: names, USA styling, ERAS = Pro tours / College / Junior, tier labels, U.S. Olympics wording, hidden sections (language toggle, CC vs Sawyer tab, national team, coverage, Rolex inbox, week ahead, tour status, ranking history, 2027 tracker, part of the game, travel, situations, field strength, Predictor tab); Olympics moved below match play.
- Merges: manual rows that match a WAGR event (U.S. Girls' Junior 2017/2019) enrich it; IWO 2024 cards attach to man-2024-il-womens-open; BlueGolf rows that match WAGR (Chick Evans 2016) are skipped; the 2019 Women's Western total is overridden to 153.
- Junior Worlds 2014/2015 and NXXT Alaqua, Bobby Jones and Lake Jovita South cards added 2 Dec (2015 Junior Worlds course: The Heights Golf Club).
- Locations (2 Dec): raw/venues.json has venues for 60 events, towns for 54 courses, and 139 checked map pins (course pins where exact, else town centres). 187/190 events are pinned. Automatic OpenStreetMap lookups were removed from the build after they misplaced courses (Cog Hill -> Cape Town, Sea Island -> Ontario).
- Map zoom (2 Dec): the shared page now loads site/map-zoom.js for both players (Carolina too, approved). The map gets + / − / reset buttons, pinch and Ctrl/⌘-scroll zoom (up to 24x past the state or country fit) and drag to pan. Picking a course in the same state keeps the zoom. Courses that share a town-centre pin still show as one pin. player.json site.scripts still exists for any future per-player add-on.
  - Still unknown: 2017 Illinois State Women's Amateur course, 2014 Drive Chip & Putt regional site, 2013 YDP Twin Lakes GC town, and the IHSA regional/sectional courses (towns known).
- Still to do: weather; ratings/model (Predictor hidden until then).
