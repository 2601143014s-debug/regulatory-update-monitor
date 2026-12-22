# Regulatory Update Monitor — runnable demo

Two ways to run this prototype:

## 1. Interactive demo (double-click, offline)

Open **`index.html`** in any browser — double-click the file. No install,
no internet, no dependencies: the 42 real announcements from the reference
run (2026-09-20 → 2026-12-21, MPFA 27 + SFC 15) are embedded in the page.

In the demo you can:

- press **▶ Run monitor** and watch the pipeline steps
  (collect → deduplicate → tag → rate → human-review flag → digest);
- filter by regulator (MPFA / SFC), impact level, business line, or keyword;
- click any card for the rating reason, suggested action and source link;
- switch to the **Alert digest** view (grouped High → Medium → Low).

Note: "Run monitor" replays the reference run for demonstration. For a live
collection, use option 2.

## 2. Live collector (Python, real data)

```bash
cd ../prototype
python3 regulatory_monitor.py            # last 92 days, writes ./output/
python3 regulatory_monitor.py --days 30  # shorter window
```

Python 3 standard library only — no `pip install`, no API key. It fetches
the public MPFA and SFC endpoints, classifies every item with a written
reason, and writes `alert_digest.html`, `announcements.json`,
`announcements.csv` and `run_log.txt`. See `../prototype/README.md` for
sources, classification rules and known limitations (IA returned HTTP 403
and was not bypassed; AMCM needs JavaScript rendering).
