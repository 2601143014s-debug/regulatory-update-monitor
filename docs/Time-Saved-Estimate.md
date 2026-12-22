Time-Saved Estimate — Regulatory Update Monitor (one page)

GUM Hong Kong  •  Candidate: Sai Mijiang (赛米江)  •  21 December 2026  •  All figures are estimates with workings shown; re-measure after 1 month live.

Measured volume (prototype backtest, 20 Sep–21 Dec 2026 = 92 days)

MPFA 27 items after de-duplication (What's New 15 + Press releases 15 + intermediary circulars 1, with 4 items appearing in more than one feed) + SFC circulars 15 = 42 items ≈ 13.9/month from 2 regulators. Impact mix: 5 High (12%) / 15 Medium (36%) / 22 Low (52%); 20/42 (48%) relevant. IA (HTTP 403 to script) and AMCM (JS-heavy) are not yet collected, so four-regulator volume is extrapolated: ×1.4 low / ×1.6 base / ×2.0 high (IA is active; AMCM is narrower and Macau-only). Base ≈ 22 items/month. One accountable checker is assumed; duplicated checking by several staff would increase savings and is not counted.

Model — minutes per month

Step

Formula

Low

Base

High

Manual: check 4 sites

checks/mo × 4 sites × min/site

8.7×4×2 = 70

21×4×3 = 252

21×4×5 = 420

Triage every item

items × min/item

19.5×3 = 59

22.2×5 = 111

27.8×8 = 222

Deep-read relevant

items × relevant% × min

19.5×40%×15 = 117

22.2×48%×25 = 266

27.8×55%×40 = 612

Write up / alert

relevant items × min

7.8×10 = 78

10.7×20 = 213

15.3×30 = 459

Manual total

324 min = 5.4 h

842 min = 14.0 h

1,713 min = 28.6 h

With tool: review High

High items (12%) × min

2.3×20 = 47

2.7×30 = 80

3.3×45 = 150

Skim Medium; ignore Low*

Medium items (36%) × min

7.0×5 = 35

8.0×8 = 64

10.0×10 = 100

Weekly QA sample + source health

min/week × 4.33

15×4.33 = 65

30×4.33 = 130

45×4.33 = 195

Tool total

147 min = 2.5 h

274 min = 4.6 h

445 min = 7.4 h

*Low items are not deleted: they appear in the weekly appendix and are sampled in QA. Scenario drivers: low = twice-weekly checking, fast triage, ×1.4 volume; base = weekday checking, backtest relevance/mix, ×1.6; high = slow sites, deep reading, ×2.0. Ranges are deliberately wide — anyone quoting a single precise figure from this data is overstating it.

Result and payback

Scenario

Saved / month

Saved / year

Payback†

Low

5.4 − 2.5 = 2.9 h

≈35 h

Slow: ~12 months; justify on miss-risk, not hours

Base

14.0 − 4.6 = 9.5 h

≈114 h (≈14 working days)

≈3–5 months

High

28.6 − 7.4 = 21.1 h

≈254 h

<2 months

†Payback vs an assumed MVP build of 24–40 hours (3–5 days: ingestion incl. IA/AMCM access work, classification, digest, QA) plus ≈1.5 h/month maintenance (rule tuning, source fixes) on top of the QA time already counted. Base net saving after maintenance ≈8.0 h/month → 24–40 h ÷ 8.0 ≈ 3–5 months. Not counted: avoided cost of a missed/late update (rework, client correction, compliance exposure), faster client communication, and duplicated checking across teams — all real, none honestly quantifiable here. Validation plan: time the current checker for 2 weeks, count IA/AMCM volume once access is solved, then re-run this table with measured inputs before claiming savings.
