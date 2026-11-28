# Weekly insights - 2026-11-22 (week 15-21.11 vs 8-14.11)

Source: Metricool brand 7803171, pulled 22.11. Reach = sum of daily account reach (not unique). Reels by publish date.

| Metric | 15-21.11 | 8-14.11 |
|---|---|---|
| Account views (IGEV05) | 8,447 | 7,118 |
| Account reach, sum of days (IGEV06) | 1,269 | 1,032 |
| Followers | 398 (16.11) -> 401 (21.11); +9 / -2 | 391 (8.11) -> 395 (14.11); +8 / -3 |
| Reels: total views (IGRE23) | 2,422 (8 reels) | 1,435 (7 reels) |
| Reels: avg 3-sec view rate | 23.9% | 22.7% |
| Reels: avg watch time | 5.6s | 4.7s |
| Reels: shares / saves / comments | 0 / 14 / 33 | 1 / 11 / 35 |
| Feed saves (IGEV15) | 4 | 9 |
| Feed shares (IGEV40) | 1 | 0 |

Top: owner reels 16.11 "מנטור שלכם גנגסטר..." 566 views, 35.6% 3-sec; 16.11 "עד מתי חיוב בכל עשירי" 450 views, 43.8% 3-sec (best ever retention). Humor/relatable owner clips beat everything.
Best designed: 18.11 FOMC announcement "מה הפד יחשוף הערב?" (ivory_editorial) 262 views, 20.5%. 17.11 NVDA announcement (noir_gold) had the best watch time, 10.8s.
Bottom: 16.11 Nostropedia ad 175 views, 19.1%; 15.11 recap reel "אנבידיה איבדה את הואנג" (velvet) 191 views, 18.6% - up from 13.7% (08.11) but still lowest-retention format apart from comment bait (14.5%).
20.11 mental reel (terminal_chart) not in Metricool reel data yet (not published or no data).

## Next week
1. Owner humor/relatable clips got 35-44% 3-sec and the two highest view counts: post 2+ of these again; designed reels stay 18-21%.
2. Announcement hooks that pose a question about a named event ("מה הפד יחשוף הערב?", "הלילה אנבידיה מזיזה הכל") held 20%+ and long watch time - keep that format for PCE/GDP (Wed 25.11 15:30).
3. Recap reel passed the 16% bar (18.6%), so keep it designed but lead with a hard number in the hook (22.11: "הנאסדק צנח 10% בשבוע"). Shares are still 0 on reels - test a direct "send to the friend who bought the dip" line.

## Added 2026-11-28 (owner request)
- nq_reel.py hook now slams in (0.6x -> 1.1x -> 1.0 with impact shake) from frame 0. Owner wants a strong, obvious zoom: do not tone it down.
- Recap reel 29.11: open on the owner's real TradingView screenshot posts/assets/2026-11-27-mnq-1d.png (MNQ1! closed 26,765.00, +664.75, +2.55% on Fri 27.11 per the screenshot). In the recap reel hook add: "image": "posts/assets/2026-11-27-mnq-1d.png", "image_crop": [0, 470, 1186, 1480], "image_anchor": [0, 40], "image_zoom": 1.8. Still confirm the weekly move from sources; do not show the TradingView logo/splash screen.
