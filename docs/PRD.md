Product Requirements Document — Regulatory Update Monitor

GUM Hong Kong  •  Department of Efficiency (DoE)  •  Candidate: Sai Mijiang (赛米江)  •  21 December 2026  •  v1.0 for demo discussion

One-line product: a daily monitor that watches the IA, MPFA, SFC and AMCM public websites, keeps every new item, summarises and rates it for GUM's MPF, ORSO, insurance & benefits and Macau work, and alerts the right people in time to act — with a human check before anything reaches clients.

1. Problem, goals and non-goals

GUM advises 900+ corporate clients (≈HKD 10 billion assets under advisory) on MPF, ORSO/voluntary schemes, corporate insurance and benefits, employee communication and research. That advice depends on four regulators publishing separately, in different formats, at unpredictable times. Today a person must remember to check, read, judge relevance and pass it on. Failure is not only wasted time: a late-noticed circular can mean outdated client guidance or a missed consultation deadline. Most items are routine, so important ones hide in noise.

Goals: (1) no relevant update missed or found late; (2) routine checking and first-pass triage automated; (3) every alert traceable to the regulator's original text; (4) a searchable archive so consultants can answer “when did this change?” in minutes. Non-goals (MVP): giving legal advice, auto-sending anything to clients, replacing Compliance judgement, monitoring non-public or paywalled sources, and covering regulators beyond the four named.

2. Users and the current process

User

What they need

Today (inferred)

Consultants (MPF / ORSO / benefits)

Early warning to review plans, brief employer HR/finance

Ad hoc checks or via trustees/insurers; duplicated effort

Compliance

Assurance GUM meets conduct/licensing/reporting duties; audit trail

Manual checks; judgement buried in email

Management

Only big changes, with impact + deadline

Depends on escalation; late or noisy

Marketing & research

Material for client comms, seminars, indices/surveys

Re-reads items consultants already read

DoE (owner)

A reliable, monitorable tool; clear failure signals

No tool; manual work is invisible until something is missed

Current process (inferred, to confirm): someone — probably Compliance and/or senior consultants — visits each site periodically, scans titles, opens what looks relevant, decides who should know, and forwards a link/note by email/Teams. With no single log, an item may be read several times or by nobody. Time estimate: backtest found 42 items/92 days from MPFA+SFC (≈14/month); four regulators ≈22/month. Base case ≈14 h/month for one checker (range ≈5.4–28.6; workings in Time-Saved Estimate) — a recurring half-day-plus, with miss risk on top.

3. Sources to watch — and why

Watch listing pages, not whole sites. Prefer official RSS/feeds/email alerts; otherwise poll listings. English first, Traditional Chinese as cross-check.

Regulator

Pages / sections

Why for GUM

MPFA (mpfa.org.hk)

What's New; Press releases; Circulars to MPF intermediaries; ORSO section (notices to administrators/employers); Enforcement news

Core business: MPF scheme/fee/administration rules (incl. eMPF, full portability), intermediary conduct, ORSO audit/compliance duties

IA (ia.org.hk)

Press releases; Circulars to licensed insurance intermediaries and to insurers; Consultation documents; Enforcement / disciplinary news

Conduct rules for insurance advice, product and disclosure requirements behind benefits/corporate insurance work

SFC (sfc.hk)

Circulars (e-Distribution); News / press releases; Consultation papers & conclusions

Investment products and advice, funds used inside MPF schemes, AML/client-data duties that may apply to GUM's licensed activities

AMCM (amcm.gov.mo)

Press releases; Circulars/guidelines for insurance and pension (private pension fund) supervision

Only for clients with Macau staff/operations — lower volume, but easy to forget entirely

Prototype reality: the prototype collected MPFA (27 items) and SFC circulars (15) for 20 Sep–21 Dec 2026. IA returned HTTP 403 to the script client and AMCM is JavaScript-heavy, so neither is in the backtest. Production must check official feeds/subscriptions and each site's terms/robots first, then use browser rendering at a polite rate if permitted — never bypass access controls. Until IA/AMCM ingestion is proven, every digest must state “IA/AMCM not yet covered”.

4. Relevance rules: include, exclude, never silently drop

Every collected item is stored and shown somewhere; “exclude” means archive as Low with a reason, not delete. That is the main defence against a false negative becoming invisible.

Rule

Examples

Include (relevant)

Changes, or signals a change to: scheme/product rules, fees, administration, employer/member obligations, intermediary conduct/licensing, advice/disclosure, AML, data/cyber duties, consultations, enforcement that sets a precedent

MPF fee or scheme-rule change; eMPF administration change; IA conduct rule for intermediaries; SFC fund/liquidity circular; Macau pension/insurance change

Exclude (Low, archived)

Routine/recurring data, ceremony and market-infrastructure items with no plausible GUM or client action

Monthly fund prices / prescribed savings rate uploads; statistics digest; forum/blog/appointment news; HKEX portal migration, clearing rules, IPO/listing items

Borderline → Medium + human review

Relevant topic but unclear duty, deadline or applicability from title/abstract; joint-regulator warnings; court/enforcement outcomes

“Welcomes court ruling on unregistered MPF marketing”; scam/data-breach warnings; provisional MPF return data (research value)

Keywords alone are insufficient (a “survey” may be routine or a data request GUM must answer), so classification uses document type + title + body, returns reason + confidence, and routes low-confidence items to a person. Rules are versioned; changes re-run the backtest before release.

5. Summary format

One card per item, plain English, 60–90 words (High items up to ~120). Fixed fields so consultants can scan and compare:

Header: regulator • date • document type • reference no. (e.g. SFC 26EC86) • business line(s) • impact rating.

What changed (1–2 sentences, facts only) and who is affected (GUM itself / employers' HR & finance / members & employees / trustees & insurers / Macau clients only).

Deadline / effective date if stated — or “none stated in source” (never invented).

Why it matters to GUM (1 sentence) and suggested action + owner (e.g. “Compliance to confirm applicability within 1 business day”).

Source link to the original, plus confidence and “needs human review” flag where applicable. Traditional Chinese title retained alongside English where the source is bilingual.

No obligations, dates or numbers beyond the source. Title-only cards say “title-only — read original”.

6. Impact rules

Tag one or more business lines: MPF, ORSO, Insurance & benefits, Macau (Macau is a geography overlay, so “MPF + Macau” is allowed). SFC items usually map to MPF (via funds/investment) or Insurance & benefits only when a concrete link exists; otherwise they stay Low rather than inflating relevance.

Rating

Definition

Typical trigger

High

Action or decision needed soon; client advice, GUM compliance, or a deadline is affected

New/changed duty or effective date; consultation closing ≤30 days; enforcement precedent; data/cyber/AML duty

Medium

Relevant and worth reading this week; no immediate deadline

Guidance/clarification, provisional data for research, borderline applicability, longer-horizon consultation

Low

No plausible action; kept for search and audit

Routine data uploads, statistics, events, appointments, unrelated market infrastructure

Concrete stakes: an MPF fee/portability change triggers client plan reviews; an ORSO audit notice creates a dated duty for named administrators/employers; an IA intermediary-conduct circular can change how benefits advice is documented; a Macau pension change matters only to clients with Macau staff, so it routes to a named subset, not everyone. Cards separate urgency from importance in text (“important, deadline in 3 months”). Backtest mix 5 High / 15 Medium / 22 Low is a prior, not a target.

7. Alert rules

Rating

Who

Channel & timing (SLA)

High

Compliance + relevant consultants + DoE owner; Management copied if client-facing impact

Immediate Teams/email alert within 2 working hours of detection (poll at least twice per working day); human-verified before sending in MVP

Medium

Relevant consultants, Compliance, marketing/research

Weekly digest (Monday); no interruption. Mediums with a consultation deadline inside 14 days are promoted to the High route

Low

Nobody pushed

Weekly digest appendix + searchable archive; sampled in QA

Digest grouped by business line, newest first, duplicates merged (MPFA items recur across What's New/Press releases; dedup on reference number where available, otherwise full normalised title (never a truncated title), listing all source pages). Nothing goes to clients from the tool — consultants/Compliance approve external wording. Source failure triggers a visible coverage warning (source + last successful check): silence must never look like “no news”.

8. MVP scope vs later

MVP: four-regulator ingestion (subject to §3), dedup, rule+AI classification with reasons, summary cards, High alert + weekly digest, archive/search, failure warnings, review queue, weekly QA. Later: TC summaries, client-segment targeting, deadline reminders, draft client letters from approved cards, feedback buttons for rule tuning, other regulators only if GUM confirms need.

Data model (per item): id, regulator, source page, title (EN/TC), date published, date detected, URL, document type, reference no., full text/hash, business lines, impact, relevance, reason, confidence, summary, deadline, suggested action/owner, review status/reviewer, alert sent at/to, rule/model version. The hash + version fields make every past decision reproducible.

9. Failure handling, risks and human checks

Source down / layout change: per-source health check (expected rows, freshness). Zero rows/parse failure → DoE alert + digest coverage warning; keep last-good data, retry with backoff, never fabricate. Volume spike/drop also alerts (page likely changed).

Misclassification (worst case High→Low): nothing deleted; Lows in weekly appendix and sampled weekly (all Lows in month 1); low-confidence items forced to human review; High alerts human-verified until precision is proven.

Hallucinated summary: summaries are grounded in extracted source text with the original link on every card; dates/numbers are copied, not generated; “none stated” is an allowed answer.

Over-alerting: if High exceeds ~20% of items over a rolling month, rules are reviewed — alert fatigue is a failure mode, not a sign of thoroughness.

Access/licensing: public pages only; respect terms/robots; prefer feeds; no circumvention of 403s or logins; store links and short summaries, not wholesale republication.

Privacy: no client or personal data in the tool; distribution lists are role-based (e.g. “MPF consultants”), not named individuals in code.

10. Success measures

Coverage: ≥98% of items captured (weekly spot-check; every miss explained). Detection lag median <4 working hours, High <2.

Quality: no missed High in QA sample; ≥80% of Highs genuinely action-worthy; summary factual errors <2%.

Use: digest open/action rate, time from alert to owner acknowledgement, consultant-reported “found it here first” vs elsewhere.

Time saved: measured against the Time-Saved Estimate baseline after 1 month (base case ≈9–10 h/month net); re-measure, don't just claim it.

Trust: number of coverage warnings correctly shown vs silent failures (target: zero silent failures).

11. Open questions for the demo

Who owns monitoring today, how often, how long does it take? (Validates §2/time estimate.)

Which IA/MPFA/SFC licences does GUM hold — which circulars create direct duties?

Teams or email? Distribution lists? Who approves High alerts/client wording?

How large is the Macau client base, and should Macau items go to all consultants or a named subset?

English only, or English + Traditional Chinese summaries? Any house style for client communications?

Existing regulator/trustee/insurer feeds we should ingest instead of scraping?

What would make you trust this enough to stop manual checking — and what error would make you switch it off?

Assumptions behind this PRD are listed separately in the Assumptions List, each with how to check it and what changes if it is wrong.
