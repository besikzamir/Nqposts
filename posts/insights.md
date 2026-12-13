# Weekly insights - 2026-12-13 (week 06-12.12 vs 29.11-05.12)

Source: Metricool brand 7803171, pulled 13.12. Reach = sum of daily account reach (not unique). Reels by publish date. IGEV19/IGEV30 pulled per week (the value depends on the query window).

| Metric | 06-12.12 | 29.11-05.12 |
|---|---|---|
| Account views (IGEV05) | 9,361 | 20,924 |
| Account reach, sum of days (IGEV06) | 2,770 | 7,208 |
| Followers (IGEV01) | 431 (05.12) -> 437 (12.12); +10 / -5 (12.12 gained/lost empty) | 417 (29.11) -> 431 (05.12); +37 / -4 |
| Reels: total views (IGRE23) | 1,444 (6 reels) | 1,973 (6 reels) |
| Reels: avg 3-sec view rate | 24.7% | 24.7% |
| Reels: avg watch time | 4.51s | 3.96s |
| Reels: shares / saves / comments | 0 / 3 / 23 | 0 / 10 / 38 |
| Designed reels only: avg 3-sec / watch | 20.9% / 4.32s (4 reels) | 25.9% / 3.94s (3 reels: 01, 02, 04.12) |
| Feed saves (IGEV15) | 5 | 6 |
| Feed shares (IGEV40) | 0 | 0 |
| Avg reach per feed post (IGEV19) | 123.67 | 247.5 |
| Avg reach per reel (IGEV30) | 147.33 | 212.17 |

Top: owner clip 08.12 "שווה לנהל סיכונים או לא?" 527 views, 46.7% 3-sec (best rate on record), 6.59s. Next: owner 06.12 comment-bait 319 views but 17.6% 3-sec (22 comments, no reach lift).
Best designed: 08.12 "3 טעויות שמחסלות חשבון פרופ" (terminal_chart) 180 views, 19.3%. 06.12 recap reel (ivory_editorial) 184 views, 25.0%.
Bottom: 09.12 FOMC announcement "הערב: הפד מעלה ריבית?" (velvet) 89 views, 21.4%, but 5.70s watch (best designed). 11.12 "הזזת את הסטופ שוב?" (noir_gold) 145 views, 17.9% (lowest designed rate).

## Next week
1. The one clip that broke out is the owner's own, framed as a direct yes/no question to the viewer (46.7% 3-sec vs 20.9% for designed reels). Get 2+ owner clips out, and phrase designed hooks as a direct question with a stake ("שווה ...  או לא?").
2. Designed reel 3-sec rate fell 25.9% -> 20.9%. The two mental reels without a real chart on frame 1 scored 17.9-19.3%. Put a real chart or owner screenshot on frame 1 (this run had no market-data access, so recap/announcement reels need an owner TradingView screenshot in posts/assets).
3. Feed reach per post halved (247.5 -> 123.7) and feed shares stayed 0. Carousel covers should carry a number or a concrete checklist people want to keep, not a question alone.

## Standing (owner, 28.11)
- nq_reel.py hook slams in (0.6x -> 1.1x -> 1.0 with impact shake) from frame 0. Owner wants a strong, obvious zoom: do not tone it down.
- Recap reels can open on the owner's real TradingView screenshot via hook "image" (example: posts/specs/2026-11-29-reel.json); do not show the TradingView logo/splash screen.
