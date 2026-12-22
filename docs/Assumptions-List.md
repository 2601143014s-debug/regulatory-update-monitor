Assumptions List — Regulatory Update Monitor

GUM Hong Kong  •  Candidate: Sai Mijiang (赛米江)  •  21 December 2026  •  Companion to the PRD

Everything I had to assume because the assignment pack does not say it. Each assumption is stated so GUM can confirm or correct it quickly at the demo; “if wrong” shows what I would change rather than defend the guess.

Assumption

Why it matters

How to check

If wrong

A1. One accountable checker (Compliance and/or a senior consultant) does most manual checking today, with others checking ad hoc.

Drives the time-saved baseline and who the tool must serve first.

Ask DoE/Compliance who checks, how often, and time one week.

If checking is duplicated by many staff, savings are larger; if nobody checks systematically, the value is risk reduction, not hours.

A2. Checking happens on working days, roughly daily for MPFA/IA and less often for SFC/AMCM.

Sets poll frequency and the High-alert SLA.

Interview the current checker; look at past forwarding timestamps.

If checks are weekly, detection lag today is worse and twice-daily polling is a bigger win; SLA can relax.

A3. GUM holds relevant IA intermediary licensing and MPF intermediary registration, so IA/MPFA conduct circulars can create direct duties.

Decides whether many circulars are High (must comply) or Medium (awareness).

Confirm licence/registration types with Compliance.

If GUM is not directly licensed for an activity, downgrade those circulars and narrow alert lists.

A4. SFC relevance is mostly indirect — via MPF constituent funds, investment advice and AML/client-data duties — not direct SFC licensing.

Prevents SFC volume (15 items/92 days in backtest) flooding consultants.

Confirm any SFC licence and which activities it covers.

If GUM is SFC-licensed for advice/dealing, SFC circulars need their own owner and more High ratings.

A5. Macau clients are a minority of the 900+ base, so AMCM items go to a subset, not everyone.

Keeps Macau coverage without alert fatigue.

Ask for approximate Macau client/staff share.

If Macau is material, AMCM gets equal SLA and a named owner; if negligible, weekly digest only.

A6. ORSO work is smaller than MPF but high-stakes per client (audit/compliance duties).

ORSO items rate Medium by default, High when a duty/deadline appears.

Ask ORSO client count and who advises them.

If ORSO is large, add dedicated ORSO source pages and owner; if dormant, archive-only.

A7. Teams and/or email are acceptable alert channels; no new app login will be adopted.

Channel choice decides whether alerts are actually read.

Ask DoE which channel staff act on fastest.

If neither works, embed in the existing intranet/CRM instead of building a dashboard.

A8. English summaries suffice internally; Traditional Chinese is needed only for client-facing material.

Halves summary cost/complexity in MVP.

Ask consultants and marketing/research.

If TC is needed internally, add TC summaries in MVP and budget review time.

A9. Regulator listing pages are the authoritative, complete record; items are not published only via email to licensees.

If false, web monitoring alone will miss items silently.

Compare one month of licensee emails/feeds vs website listings.

Ingest the email/feed channel too; website becomes the cross-check.

A10. Official RSS/feeds or subscription alerts exist for at least some sources, and public-page polling is permitted within site terms.

Determines ingestion method and legal/technical risk (IA returned HTTP 403 to the prototype script).

Check each site's feeds, terms and robots; ask regulators if unsure.

Use feeds/browser rendering with permission; if polling is not permitted, rely on subscriptions + manual check for that source and label coverage honestly.

A11. Backtest volume (42 items/92 days, MPFA+SFC) is broadly representative; IA+AMCM add ≈60% more items (range 40–100%).

Underpins staffing, alert volume and time-saved maths.

Count IA/AMCM listings over the same 92 days once access is solved.

Re-run the estimate with real counts; adjust digest length and QA sample size.

A12. Impact mix in backtest (5 High / 15 Medium / 22 Low) is roughly typical, not a quiet/busy quarter artefact.

Sets expected alert load (~3 High/month) and fatigue risk.

Label the prior quarter and compare; track rolling mix after launch.

If Highs are far more frequent, tighten High definition or add a “critical” tier.

A13. A human can verify High alerts within 2 working hours on working days (named owner + backup).

MVP safety depends on this review step.

Confirm owner/backup and holiday cover with Compliance/DoE.

Without cover, send unverified High alerts clearly labelled, or accept next-day SLA — do not pretend review happens.

A14. No client or personal data needs to enter the tool; role-based distribution lists are enough.

Keeps privacy/security scope small and approval fast.

Confirm with Compliance/IT; check data-retention expectations.

If client segmentation is required, add access controls and a privacy review before launch.

A15. Consultants will trust-but-verify: read the original for High items rather than acting on the summary alone.

Summary length and “read original” prompts assume this behaviour.

Observe pilot users for 2 weeks; survey after first month.

If summaries are acted on directly, lengthen High summaries, add verbatim key quotes, and strengthen review.

A16. DoE can own ongoing running (source health, rule tuning, QA) at ≈1–2 hours/month after setup.

Payback calculation includes this maintenance cost.

Agree owner and time budget before build.

Without an owner, the tool will silently rot; better to run a smaller MPFA-only version well.

Priority checks before building the real version: A1/A2 (current process and time), A3/A4 (licensing → relevance), A9/A10 (completeness and permitted access, especially IA/AMCM), A13/A16 (human review and ownership). The rest can be settled in a 2-week pilot.
