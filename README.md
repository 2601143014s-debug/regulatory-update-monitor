# Regulatory Update Monitor — submission index

Candidate: Sai Mijiang (赛米江) · GUM Hong Kong, Department of Efficiency ·
Junior AI Product Manager take-home · 21 December 2026
(HR agreed submission by 24 December 2026.)

## What this is

A working prototype that collects public regulator announcements (MPFA and
SFC collected end-to-end; IA and AMCM designed for but not yet collected —
see honesty note below), tags each with a GUM business line
(MPF / ORSO / Insurance & benefits / Macau), rates impact High / Medium / Low
with a written reason, and produces an alert digest. Reference run:
42 announcements, 20 Sep – 21 Dec 2026 (92-day span), High 5 / Medium 15 /
Low 22.

## Deliverables, mapped to the assignment table

| # | Assignment deliverable | File here |
|---|---|---|
| 1 | PRD (English, max 4 pages) | `docs/PRD.md` (PDF in submission package) |
| 2 | Flowcharts (current + proposed) | PDF/PNG in submission package |
| 3 | AI prompt log | `docs/AI-Prompt-Log.md` |
| 4 | Work-in-progress log (timestamped) | `docs/Work-in-Progress-Log.md` |
| 5 | Assumptions list | `docs/Assumptions-List.md` |
| 6 | Prototype (repo / demo / recording) | `demo/index.html` (double-click, offline) + `prototype/regulatory_monitor.py` (live collector); this GitHub repository |
| 7 | Sample alert digest | `Sample-Alert-Digest.html` |
| 8 | Time-saved estimate (one page, with working) | `docs/Time-Saved-Estimate.md` |
| — | Backtest + ongoing plan (Part 4) | `docs/Backtest-and-Ongoing-Plan.md` |

## How to run it (30 seconds)

1. **Demo:** double-click `demo/index.html`. Press **▶ Run monitor**, filter
   by regulator / impact / business line / keyword, click any card for its
   rating reason and suggested action, switch to the Alert digest view.
   Offline, no install. ("Run monitor" replays the reference run.)
2. **Live collector:** `cd prototype && python3 regulatory_monitor.py`
   (Python 3 standard library only, no API key). Writes a fresh digest,
   JSON, CSV and run log to `prototype/output/`.

## Honesty note — coverage

IA returned HTTP 403 to the script client and was **not** bypassed; AMCM
pages require JavaScript rendering. Insurance & benefits and Macau therefore
have no automated coverage in this prototype, and every digest says so.
The PRD designs the production route (official feed / permission / agreed
headless collection). One real miss is documented in the backtest (§4.1):
MPFA fee-cut proposals reported in the press on 17 Dec 2026 never appeared
in the feeds collected.

## Suggested reading order

PRD → demo (2 minutes) → backtest §4 (what it missed) → time-saved estimate
→ prompt/WIP logs.
