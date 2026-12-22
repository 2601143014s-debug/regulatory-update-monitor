# Regulatory Update Monitor — prototype

Take-home prototype for GUM (Hong Kong), Junior AI Product Manager role,
Department of Efficiency. It watches public regulator announcements, tags each
with a GUM business line (MPF / ORSO / Insurance & benefits / Macau), rates
impact High / Medium / Low with a written reason, and produces an alert digest.

**Collected today:** MPFA (What's New, press releases, circulars to MPF
intermediaries) and SFC (circulars). **Not collected:** IA and AMCM — see
[Known limitations](#known-limitations). The PRD designs for all four; this
prototype implements two end-to-end rather than four half-way.

Reference run (21 December 2026, 92-day window 2026-09-20 → 2026-12-21):
42 announcements — MPFA 27 after de-duplication (2026-09-28 → 2026-12-21),
SFC 15 (2026-09-30 → 2026-12-15); ratings High 5 / Medium 15 / Low 22.
Outputs from that run are in `output/`.

## Requirements

- Python 3 (developed on 3.12; any recent 3.x should work)
- **Standard library only** — no `pip install`, no API key, no login
- Internet access to `www.mpfa.org.hk` and `apps.sfc.hk`

## How to run

```bash
cd prototype
python3 regulatory_monitor.py              # last 92 days (~3 months), writes ./output/
python3 regulatory_monitor.py --days 30    # shorter look-back window
python3 regulatory_monitor.py --outdir /tmp/out
```

Exit code is `0` if at least one item was collected, `1` if nothing was
(e.g. all sources unreachable). One source failing does **not** kill the run:
the failure is logged, recorded in `announcements.json` under `failures`, and
the digest is built from whatever was collected.

## Outputs (in `--outdir`, default `./output/`)

| File | Contents |
|---|---|
| `alert_digest.html` | Human-readable digest grouped High → Medium → Low; each item shows date, regulator, document type, business line(s), confidence, human-review flag, summary, suggested action, and a link to the original |
| `announcements.json` | Every collected item with all fields (tags, rating, reason, confidence, `needs_human_review`, summary, suggested action, source URL), plus generation time, window start and any source `failures` |
| `announcements.csv` | Flat version of the same for spreadsheet review / hand-labelling |
| `run_log.txt` | Per-source fetch log: pages fetched, rows seen, items in window, failures. Check this first if counts look wrong |

Nothing is silently dropped: Low items are in the digest and the CSV,
archived and searchable — they are just not pushed at anyone.

## Sources / endpoints

All public, no authentication. These are the same JSON endpoints the
regulators' own public pages call (found by reading the pages' markup/JS —
e.g. MPFA pages carry a `data-api-path` attribute; note press releases use a
different path from What's New, which cost some debugging time).

| Regulator | Source page | Endpoint used |
|---|---|---|
| MPFA | What's New — `https://www.mpfa.org.hk/en/whats-news` | `POST https://www.mpfa.org.hk/api/feature/article/data` |
| MPFA | Press releases — `https://www.mpfa.org.hk/en/info-centre/press-releases` | `POST https://www.mpfa.org.hk/api/feature/pressrelease/data` |
| MPFA | Circulars to MPF intermediaries — `https://www.mpfa.org.hk/en/supervision/mpf-intermediaries/circulars` | Server-rendered HTML page, parsed directly (PDF links) |
| SFC | Circulars — `https://apps.sfc.hk/edistributionWeb/gateway/EN/circular` | `POST https://apps.sfc.hk/edistributionWeb/api/circular/search` |

De-duplication: same regulator + SFC reference number, or same regulator +
full normalised title (MPFA's What's New and press-release feeds overlap).
Do not shorten the dedup key: an early version keyed on truncated titles and
falsely merged three distinct SFC AML/CFT circulars that share a long prefix
(15 items collapsed to 12). Counts before/after dedup are in the run log.

## How classification works

Deliberately transparent keyword rules, not a model — every rating carries
the signal that produced it (`impact_reason`), so a reviewer can disagree in
seconds:

- **Routine phrases** (fund-price uploads, prescribed savings rate, blogs,
  outreach visits, statistical digest…) → **Low**
- **Subject signals** (fees, portability, contribution obligations, conduct,
  data breach / client-information protection, cybersecurity, fraud /
  early-withdrawal controls, consultations, guidelines…) → **High**
- **Topic signals** (MPF, fund, investment, employer, AML/FATF…) with no
  immediate rule/deadline change → **Medium**
- A **circular is a format, not an impact level**: format alone never makes
  an item High (v1 did this and produced 13 Highs in a quarter — useless).
- **Blogs / speeches / outreach events are capped at Medium**: a blog about a
  reform is an early signal, not the operative rule.
- **SFC out-of-scope topics** (clearing, IPO/sponsor/bookbuilding, HKEX
  market plumbing, uncertificated securities) → **Low**, unless an in-scope
  topic (funds, client information, AML…) is also present.
- `needs_human_review` is set for every High item and every low-confidence
  rating. In the reference run that was 7 of 42 items.

Summaries are **template-generated from the title, date, document type and
rating**. The prototype does not fetch full texts, and the digest says so.
That is intentional: a fluent summary generated from a title alone would
invent deadlines and obligations. See the LLM seam below for the production
path.

## Politeness / robots

- Descriptive `User-Agent`
  (`GUM-Regulatory-Monitor-Prototype/0.1 (+public-data research; …)`)
- ≥ 1.5 s between requests; page caps as a safety net; stops paging once
  items fall before the window cutoff
- Public pages only, no login, no personal or client data
- MPFA `robots.txt` allows crawling; SFC `robots.txt` disallows only
  unrelated paths (`/dod/`, `/publicregWeb/`, …), not the circulars area
- **IA returned HTTP 403** to this client (including press-release pages,
  including with a browser user-agent; the robots.txt fetch was
  disconnected). That was treated as a boundary, not an obstacle to engineer
  around: no fingerprint spoofing, no user-agent rotation. Production route
  is an official feed, an email subscription, or permission to poll —
  agreed with GUM Compliance — or a headless-browser collector run with the
  IA's knowledge.

## Known limitations

1. **IA not collected** (HTTP 403, above) — the Insurance & benefits line has
   no automated coverage in this prototype.
2. **AMCM not collected** — announcement pages require JavaScript; a plain
   HTTP client sees an empty shell. Fix is headless browser or finding the
   underlying API the page calls. AMCM content may also not be English-first;
   this prototype handles English sources only.
3. **SFC coverage is circulars only.** Press releases and consultations are
   not wired up (the SFC news API timed out once during development).
4. **Feed dependence.** If a regulator publishes outside the watched feeds,
   the tool is blind. Worked example: MPFA fee-cut proposals reported in the
   press on 17 December 2026 never appeared in the collected MPFA feeds
   (latest What's New item in the run: 15 December) and were missed. See the
   backtest document, §4.1, for mitigations (consultations/speeches pages,
   labelled press watch, silence-as-signal topic monitoring).
5. **Title-only classification and summaries.** Deadlines or obligations
   buried in a PDF are invisible until a human opens it. Summaries are triage
   aids, not advice; every High item requires reading the original.
6. **Keyword brittleness.** New terminology can slip past; a familiar keyword
   in an irrelevant context over-alerts (in the reference run, two SFC
   HKIDR-DM derivatives investor-ID circulars were rated Medium where Low was
   right — documented in the backtest, §4.2, with the one-line fix).
7. **No client mapping.** Items are tagged by business line, not by which of
   GUM's 900+ clients they affect. That join needs GUM client data and a
   permissions model (rollout phase 3 in the backtest document).

## How to extend

**Add a regulator / source.** Write a `collect_*` function returning a list of
dicts with `regulator`, `source_page`, `date` (ISO), `title`, `url`,
`doc_type` (and `ref_no` if the source has stable reference numbers — dedup
will use it), then add it to the `jobs` list in `main()`. Business-line
tagging already handles `IA` → Insurance & benefits and `AMCM` → Macau.
Keep the failure isolation: a new source that throws must log and degrade,
not kill the digest. Add a per-source heartbeat expectation (a source
returning zero for 10 working days should alarm — see backtest §7.2).

**LLM summariser seam.** `summarise(item, classification)` is the single
replacement point; it returns `(summary, suggested_action)` and nothing else
in the pipeline changes. Production version should:

1. Fetch the announcement full text / PDF first — never summarise from the
   title alone.
2. Constrain output to a fixed schema: what changed / who is affected /
   effective date or deadline / suggested GUM action.
3. Require a verbatim supporting quote from the source for each factual
   claim; reject and regenerate (or fall back to the template) if a claim is
   not grounded in the source text.
4. Keep the source link, the rating reason, and the human-review flag for
   High items. No client-facing use without a named human approving it.

**Tune the rules.** Signal lists live at the top of the classification
section (`ROUTINE`, `HIGH_SIGNALS`, `MEDIUM_SIGNALS`, `SFC_OUT_OF_SCOPE`,
`SFC_IN_SCOPE`). Change them in small dated batches and re-run the backtest
window before releasing, so a fix for one item cannot silently break others.
First queued fix: drop/scope `"investor identification"` in `SFC_IN_SCOPE`
(the HKIDR-DM over-calls).

## File list

```
prototype/
├── README.md                  this file
├── regulatory_monitor.py      collector + classifier + digest writer (stdlib only)
└── output/                    reference run, 21 Dec 2026 (92-day window)
    ├── alert_digest.html      digest grouped by impact
    ├── announcements.json     all 42 items, full fields
    ├── announcements.csv      flat version for review/labelling
    └── run_log.txt            per-source fetch log
```

Related submission documents (in `../`): PRD, flowcharts, backtest and
ongoing plan, AI prompt log, work-in-progress log, sample alert digest.

## Interactive demo (no Python needed)

`../demo/index.html` is a single-file, offline demo of this prototype:
double-click to open in a browser. It embeds the 42 announcements from the
reference run and lets you replay the pipeline ("Run monitor"), filter by
regulator / impact / business line / keyword, inspect rating reasons, and
view the alert digest. See `../demo/README.md`.
