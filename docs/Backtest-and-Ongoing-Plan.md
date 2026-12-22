Backtest and Ongoing Plan

Part 4 — Regulatory Update Monitor  ·  Run of 21 December 2026  ·  Window 20 September – 21 December 2026 (92 days)

This document reports what the prototype actually did on roughly three months of regulator announcements, where it was wrong, and how it would be run, monitored and improved if GUM adopted it. All figures below come from the run of 21 December 2026; the raw outputs (announcements.json / .csv, alert_digest.html, run_log.txt) are in the prototype folder and can be re-generated with one command.

Headline: on the 42 announcements it collected, the tool caught all five items I had independently labelled High, and matched my hand rating exactly on 40 of 42. That sounds better than it is. The labels are mine, they are based on titles only, and the collection itself is incomplete: two of the four regulators (IA and AMCM) contributed nothing, and at least one genuinely important MPFA development in the window — the fee-cut proposals reported in the press on 17 December — never appeared in the feeds the tool reads. Section 4 is the honest part; please read it before the metrics.

1. Method

The prototype (regulatory_monitor.py, Python 3 standard library only) collects public announcements, de-duplicates them, tags each with a GUM business line (MPF / ORSO / Insurance & benefits / Macau), rates impact High / Medium / Low with a written reason, and writes a digest grouped by impact. Classification is deliberately rule-based and transparent rather than model-based: every rating carries the keyword signal that produced it, so a reviewer can disagree in seconds. Summaries are template-generated from the title, date, document type and rating — the prototype does not fetch or read the full text of each announcement, and it says so in the digest. That is a real limitation (Section 6), but it also means the prototype cannot hallucinate content that is not in the title.

Window: 20 September to 21 December 2026 (92-day span, the assignment's “last 3 months”).

Sources collected: MPFA “What's New” feed, MPFA press releases, MPFA circulars to MPF intermediaries, and SFC circulars via the e-Distribution search API. These are the same JSON endpoints the regulators' own public pages call; no login, no personal data, ≥1.5 s between requests.

Sources attempted but not collected: IA and AMCM — see Section 2.

De-duplication: same regulator + SFC reference number, or same regulator + full normalised title. This matters because MPFA's What's New and press-release feeds overlap.

Ground truth for scoring: before looking at the tool's ratings in detail, I hand-labelled all 42 collected titles High / Medium / Low from the perspective of a GUM consultant (relevant = Medium or High). I then compared. The weaknesses of this are spelled out in Section 4.3 — it is a sanity check, not a validation study.

2. Coverage: what was collected, and what was not

Source

Items in window

Date range

Notes

MPFA — What's New

15

—

JSON feed behind mpfa.org.hk/en/whats-news

MPFA — Press releases

15

—

Separate feed; overlaps What's New

MPFA — Circulars to intermediaries

1

30 Nov 2026

Server-rendered page; only one circular in window

MPFA subtotal after de-duplication

27

28 Sep – 21 Dec 2026

4 items appeared in more than one MPFA feed

SFC — Circulars (e-Distribution)

15

30 Sep – 15 Dec 2026

Search API; reference numbers 26EC59–26EC86 in window

IA (Insurance Authority)

0 — not collected

—

Site returned HTTP 403 to the script client

AMCM (Macau)

0 — not collected

—

Announcement pages require JavaScript

TOTAL

42

28 Sep – 21 Dec 2026

MPFA 27 + SFC 15

Two failures deserve plain language. First, the IA website returned HTTP 403 to the prototype's HTTP client — including its press-release pages, and including when the client presented a browser user-agent; even fetching robots.txt was disconnected. I did not try to circumvent that. A regulator blocking automated access is a signal to stop and ask, not an obstacle to engineer around: in production this becomes a conversation (is there an official feed, an email subscription, or permission to poll politely?) or a headless-browser collector run with the IA's knowledge. Until then, the Insurance & benefits line has no automated coverage at all, which for GUM is arguably the second-most-important line. Second, AMCM's pages render their lists with JavaScript, so a plain HTTP client sees an empty shell; that one is a straightforward engineering fix (headless browser, or find the underlying API the page calls, as I did for MPFA and SFC), just not one I finished in the time available.

The SFC news API also timed out once during development; the circulars API worked and is what the prototype uses. SFC press releases and consultations are therefore not covered yet — a gap, because SFC consultations on fund authorisation or disclosure would matter to GUM even though most SFC circulars do not.

3. What it caught

Ratings across the 42 items: High 5, Medium 15, Low 22 (MPFA: High 4 / Medium 8 / Low 15; SFC: High 1 / Medium 7 / Low 7). The five High items, with the tool's stated reason:

Date

Regulator

Announcement

Why High

15 Dec 2026

SFC

Circular — Protection of client information and handling of data breaches (26EC86)

Client-data protection duties; GUM holds client and member data

2 Dec 2026

MPFA (joint HKMA/SFC/IA/MPFA)

Regulators urge public to guard against scams and frauds following data breaches

Fraud warning clients and members may ask about; all four regulators jointly

30 Nov 2026

MPFA

Circular to intermediaries — Heightening vigilance against cybersecurity risks

Cybersecurity expectations for firms handling client data

25 Nov 2026

MPFA

Phase One MPF Full Portability to commence on 21 December; trustees issuing notices to members

Changes how members can move MPF benefits; client communication needed

28 Sep 2026

MPFA

Enhanced measures to combat false early withdrawal of MPF

Fraud/early-withdrawal controls affecting members directly

These five are, I believe, the right five. Two are data/cyber items in a fortnight (15 Dec SFC, 30 Nov MPFA, plus the 2 Dec joint scam warning) — exactly the kind of clustering a human skimming one regulator at a time might miss and a combined digest makes obvious. Full Portability commencing 21 December is the clearest client-facing change in the window. The September false-early-withdrawal measures are the kind of item that generates member enquiries.

At Medium level the tool kept, among others: the MPFA reminder to ORSO administrators and employers on statutory audit obligations (27 Oct — the only ORSO-tagged item in the window, correctly tagged MPF + ORSO); two SFC circulars on SFC-authorised funds (liquidity risk management, 28 Oct; FASTrack fund authorisation, 28 Oct); three SFC AML/CFT circulars (FATF statements and webinar materials); the MPFA welcome of a court ruling on unregistered MPF marketing (3 Dec); and MPFA provisional investment-return data (6 Oct). At Low it correctly parked routine material: monthly constituent fund price uploads, prescribed savings rate notices, statistical digest, chairman's blogs, conference and outreach visits, and SFC market-plumbing circulars (HKEX portal migration, clearing amendment rules, sponsor/bookbuilding, dual IPO listing framework, uncertificated securities seminar). Nothing was silently dropped: Low items are in the digest and the CSV, archived and searchable, just not pushed at anyone.

4. What it missed or got wrong

4.1 The miss that matters: MPFA fee-cut proposals (17 December)

Press coverage on 17 December 2026 reported MPFA fee-cut proposals. For GUM — 900+ corporate clients, MPF plan evaluation and benchmarking at the core of the offer — MPF fees are about as relevant as a topic gets; the business pack's own worked example is “MPF fee or scheme rule change: consultants may need to review client plans and tell employers.” The tool did not catch it, for a simple and instructive reason: it never appeared in the feeds collected. The latest What's New item in the run is dated 15 December (the November fund-price upload); the press-release feed's latest is 21 December (an appointment announcement). Either the fee proposal was published somewhere the tool does not look (a consultation page, a speech, a Legislative Council paper), or it was briefed to press before formal publication, or it sits in a part of the MPFA site outside the two feeds. I could not determine which from the collected data, and I would rather say that than guess.

The lesson generalises, and it is the most important finding of this backtest: a monitor is only as good as its source list, and “the regulator's news feed” is not the same as “everything the regulator says.” Mitigations, in order of value: (1) widen MPFA coverage to consultations and speeches/guidelines pages; (2) add a press watch (a small set of Hong Kong financial-press searches for “MPFA fee”, “Full Portability” etc.) explicitly labelled as press, not regulator, so a briefing-to-press still surfaces within a day; (3) treat absence as information — if a feed that normally updates weekly goes quiet, or if a topic GUM cares about (fees) has produced nothing for a quarter, flag it for a human to check rather than reporting “nothing happened.”

4.2 Misratings within the collected set

Against my hand labels, exactly two items were rated differently, both over-calls (tool Medium, my label Low), both SFC circulars dated 30 September 2026 on the Hong Kong Investor Identification Regime for the exchange-traded derivatives market (HKIDR-DM): the implementation roadmap (26EC61) and obtaining client consent (26EC60). Investor identification for derivatives trading has no plausible path to GUM's MPF/benefits advice, so Low is right. Why did the tool over-call? “Investor identification” was on my SFC in-scope list (I was thinking of fund-investor disclosure), which vetoed the out-of-scope rule that correctly caught the other derivatives/market-plumbing items; with no strong topic signal left, the fallback “a circular with no signal gets Medium and a human skim” fired. Note the failure mode is the safe direction — over-alerting with a low-confidence flag and needs_human_review = true — but two false Mediums in one day is how alert fatigue starts. The fix is narrow: make the in-scope veto topic-specific (fund / unit trust / client information) and drop “investor identification”, or scope it to non-derivatives contexts. I have left the behaviour as-run in the submitted outputs so the numbers in this document match the files; the fix is a one-line change and is first on the improvement list in Section 7.

There were no under-calls within the collected set: nothing I labelled Medium or High was rated Low, and all five hand-labelled High items were rated High. I do not fully trust that result — see 4.3.

4.3 Metrics, with the caveats attached

Measure

Result

How to read it

Hand labels (mine, title-only)

High 5 / Medium 13 / Low 24

Relevant = Medium + High = 18 of 42

Tool ratings

High 5 / Medium 15 / Low 22

Relevant = 20 of 42

Exact rating match

40 / 42 (95%)

Disagreements are the two HKIDR-DM over-calls

Relevance precision

18 / 20 = 90%

Of items the tool called relevant, 90% were (by my labels)

Relevance recall (collected set)

18 / 18 = 100%

Nothing relevant was rated Low — within what was collected

High recall

5 / 5

All hand-labelled High items caught as High

Title-only labels. Both my labels and the tool's ratings rest on titles. A blandly titled circular can contain a hard deadline; a dramatic title can be a speech. Real validation needs labels from reading the documents, ideally by a GUM consultant, not by the person who wrote the rules.

Author-labelled. I wrote the classifier and the labels, so agreement is partly me agreeing with myself. The two disagreements are more informative than the 40 agreements.

Collected-set recall ≠ real-world recall. 100% recall over 42 collected items says nothing about the IA and AMCM items never collected, SFC press releases/consultations not yet wired up, or the 17 December fee proposals that bypassed the feeds. True recall over “everything that mattered to GUM in the quarter” is unknown and certainly below 100%. Anyone quoting the 100% without this sentence is misquoting it.

Small numbers. 42 items, 5 High. One item either way moves precision by ~5 points. Treat the metrics as a smoke test that the rules are not broken, not as measured accuracy.

4.4 Bugs found and fixed during the build (kept in, because they are the point)

De-duplication ate real items. V1 keyed de-duplication on a truncated title; three distinct SFC AML/CFT circulars share a long common prefix and were falsely merged (15 SFC items collapsed to 12). Fixed by keying on SFC reference number / full normalised title. Lesson: de-duplication is where silent data loss hides; count before and after, always.

“Intermediaries” ≠ insurance. An early rule tagged anything mentioning intermediaries as Insurance & benefits, which mislabelled SFC circulars. Removed; business line now comes from regulator + specific topic keywords.

“Circular = High” inflated everything. V1 treated the document format as an impact signal and produced 13 High items in the window — useless as an alert. A circular is a format, not an impact level. High now requires a subject signal (fees, portability, conduct, data protection, fraud controls, deadlines…).

A blog about a reform is not the reform. The chairman's blog on Full Portability initially rated High. Blogs, speeches and outreach events are now capped at Medium: they are early signals to track, not operative rules to escalate.

Wrong endpoint, silent zero. The MPFA press-release feed initially returned nothing because I guessed the API path (/article/ instead of /pressrelease/). The correct path was in the page's own data-api-path attribute. A feed returning zero must alarm, not pass quietly — this becomes a health check in Section 7.

5. Comparison with reading by hand

I do not know GUM's current rota, so this is an estimate with its working shown, to be corrected in the demo conversation. Assume one person checks four regulator sites, skims new items, reads the relevant ones properly, and forwards what matters. In this window the two collected regulators alone produced 42 items in 92 days — roughly one item every two days, but arriving in clumps (three SFC circulars on 30 September; a cyber/data cluster across 30 November–15 December).

Manual (estimated)

With the monitor

Checking four sites

~10–15 min per check; daily on working days ≈ 45–60 min/week even when nothing is published

Automated poll; human time only when something is flagged

Triage of ~3–4 items/week (MPFA+SFC rate in window)

~5 min skim each to decide relevance ≈ 15–20 min/week

Digest pre-sorted High/Medium/Low with reasons; skim Mediums in weekly digest ~10 min/week

Reading High items properly

Unchanged — a person must read the original

Unchanged, and the tool insists on it (human-review flag, link to source)

Coverage when the checker is on leave / busy

Depends on memory and rota; items noticed late or missed

Runs regardless; failures alarm instead of failing silently (Section 7)

Consistency

Depends who checks; thresholds drift

Same rules every run; disagreements are visible because every rating shows its reason

Audit trail

Emails/forwards, if kept

Every run archived: what was collected, how rated, why, who was alerted (JSON/CSV + run log)

On those assumptions the saving is of the order of 45–75 minutes a week of checking-and-triage time for one checker — call it roughly 40–60 hours a year on that narrow scope. The separate Time-Saved Estimate models the wider workflow (deep-reading and write-ups included) and gives a base case of 9.5 h/month; the two figures differ because their scopes differ, and both are shown so neither is mistaken for the other. Plus the less countable benefit that nothing waits for someone to remember. But the honest comparison cuts both ways. A human checker reading the IA site and the financial press would very likely have caught the 17 December fee proposals that this tool missed, and would read full texts rather than titles. The right claim is not “the tool replaces the checker”; it is “the tool does the remembering, collecting and first sort, so the checker's time goes on reading the five things that matter and on the sources the tool cannot yet reach.” If the tool's existence becomes a reason to stop all manual checking before IA/AMCM coverage exists, it will have made GUM worse off, not better. The rollout plan in Section 7 is sequenced to avoid exactly that.

6. Limitations (summary)

IA not collected (HTTP 403 — needs permission/feed/headless approach); AMCM not collected (JavaScript-rendered). Insurance & benefits and Macau lines therefore have no automated coverage in this prototype.

SFC coverage is circulars only; press releases and consultations not yet wired up (news API timed out once in development).

Title-only classification and template summaries: no full-text reading, so deadlines or obligations buried in a PDF are invisible until a human opens it. Summaries restate the title and rating rationale; they are triage aids, not advice.

Keyword rules are brittle in both directions: new terminology (a reform with a new name) can slip past; a familiar keyword in an irrelevant context over-alerts, as HKIDR-DM showed.

Feed dependence: if a regulator publishes outside the watched feeds — as apparently happened with the 17 December fee proposals — the tool is blind and, worse, confidently quiet.

English-language sources only in this prototype; Chinese-language announcements (relevant for AMCM especially) are not handled.

No client mapping: the tool tags business lines, not which of the 900+ clients are affected. That join (client × scheme type × Macau presence) is where the real value sits, and it needs GUM's client data and permissions model.

7. Ongoing plan

7.1 Schedule and alert routing

Polling: twice each working day (e.g. 09:00 and 16:30 HKT, after regulators' typical posting times — to be confirmed against observed timestamps), plus a Monday-morning catch-up run covering the weekend. Regulators rarely publish at weekends; twice-daily is about not letting a Friday-afternoon circular wait until Tuesday.

High: immediate alert to Compliance + the relevant business-line consultants (MPF / ORSO / Benefits / Macau owners), with title, reason, source link and suggested action. Every High requires a named human to confirm “read / action decided” — the alert is not closed by being sent.

Medium: weekly digest (Monday) to consultants and marketing/research, grouped by business line. Mediums with a consultation deadline inside 14 days are promoted to the High route.

Low: no push. Archived, searchable, included as a weekly-digest appendix with a one-line count so the archive's existence is not forgotten.

Routing table (owner per business line, deputies for leave) is configuration, not code, owned by Compliance/DoE and reviewed quarterly.

7.2 Monitoring and health checks — so it cannot fail silently

The two scariest failures in this backtest were silent ones: a feed returning zero because of a wrong endpoint, and a major topic simply not appearing. The ongoing design treats silence as a signal:

Per-source heartbeat: every run logs items fetched per source (as run_log.txt already does). Alert DoE if a source errors, returns zero new items for 10 working days, or its item count drops sharply versus its trailing average.

Schema checks: if a feed's JSON shape changes (fields renamed, dates unparseable), fail loudly to DoE and keep the last good digest clearly labelled stale — never publish a digest built on half-parsed data.

Canary items: a small set of known historical announcements (e.g. the 25 Nov Full Portability release) re-checked weekly; if the collector can no longer find/parse them, something upstream changed.

Topic watch: standing watchlist of GUM-critical topics (MPF fees, portability, eMPF changes, intermediary conduct, data/cyber). If a watchlist topic produces nothing from any source for a quarter, a human checks press and regulator speeches manually — the fee-gap lesson, institutionalised.

Digest receipt: the weekly digest includes a one-line health summary (sources OK / degraded, items this week vs average), so a dead tool is visible to its readers, not just its maintainer.

7.3 QA sampling and human checks

100% human review of High items before any client-facing use (already flagged in the prototype: 7 of 42 items carried needs_human_review — 5 High + 2 low-confidence).

Weekly sample: reviewer re-rates a random 10% of Medium/Low items from the full text, blind to the tool's rating where practical; disagreements logged with reasons.

Monthly: one consultant labels the month's items independently; precision/recall recomputed on full-text labels, reported with the same caveats as Section 4.3 and tracked over time rather than quoted once.

Any missed High discovered by any route (press, client, trustee) triggers a same-week post-mortem: was it uncollected, misrated, or misrouted? Each cause has a different fix.

7.4 Improvement loop

Feedback capture: one-click “useful / not useful / wrong rating” on each digest item, with optional free text. Feedback is reviewed fortnightly by DoE + a rotating consultant; rule changes are made in small, dated batches with the backtest re-run before release, so a fix for one item cannot silently break five others.

Rule tuning first, model second: the HKIDR-DM fix and watchlist additions are rule changes. Rules stay the backbone because they are auditable; a model is added where rules are weak — reading full text.

LLM summary seam: summarise() in the prototype is the single replacement point. Production version: fetch the announcement full text/PDF, pass only that text to the model with a fixed output schema (what changed / who is affected / effective date or deadline / suggested GUM action), require a verbatim supporting quote for each factual claim, and reject/regenerate any summary whose claims are not grounded in the source. The source link and “check the original” instruction stay. No summary is ever generated from a title alone by a model — that is how plausible inventions happen (see prompt log).

Classifier upgrade path: once a few months of consultant-labelled, full-text examples exist, evaluate a model-based classifier against the rules on the same labelled set; adopt only if it beats rules on High recall without hurting precision, and keep the rule-based reason strings as the explanation layer.

Source expansion: IA (via agreed feed/permission or headless browser), AMCM (headless/API discovery, Chinese + English), SFC press releases and consultations, MPFA consultations/speeches, and a clearly-labelled press watch.

7.5 Rollout phases

Phase

Scope

Exit criterion

0 — Shadow (2–4 weeks)

Tool runs daily; digest goes only to DoE + one consultant; manual checking continues unchanged

No missed High vs manual process; health checks firing correctly

1 — Assisted (1–2 months)

High alerts to Compliance + line owners; weekly Medium digest; manual check reduced to IA/AMCM + press only

QA sample disagreement <10%; alert acknowledgement working

2 — Coverage complete

IA + AMCM + SFC/MPFA consultations & press watch live; LLM summaries with source-grounding behind human review

All four regulators collected or formally excepted with a manual owner

3 — Client mapping

Join to client data: which clients/schemes a High item touches; draft client-communication prompts for consultant approval

Compliance sign-off on data use; no client message sent without named human approval

At every phase the manual process is retired only for sources the tool demonstrably covers. The failure mode to avoid is the confident, quiet tool and the reassured team — this backtest contains a worked example of exactly that, dated 17 December.
