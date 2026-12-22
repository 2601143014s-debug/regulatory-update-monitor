Work-in-Progress Log

21 December 2026, afternoon session, plus an improvement pass the same evening  ·  Times approximate (HKT)  ·  Decisions and dead ends as they happened

A note on timing, briefly and without dressing it up: HR agreed an extension to 24 December, and this log is from the session in which I actually built it on 21 December 2026, using AI assistance heavily and in parallel where possible. Times are approximate. I would rather submit an honest log than a fabricated one.

Time (approx.)

What happened

~16:30~13:30

Read the assignment and business pack properly. Marking weights noted: thinking/detail 35, prototype 20, time saved 15, business understanding 15, AI judgment 10, English 5. Decision: collector first (long pole), logs written as I go, backtest honesty over digest polish. GUM in one line for myself: 900+ corporate clients, MPF + employee benefits, four regulators (IA/MPFA/SFC/AMCM), users = consultants, compliance, management, marketing/research.

~16:35~13:50

Source hunting. MPFA and SFC pages are shells over JSON endpoints — inspected what the pages themselves call. MPFA What's New: POST /api/feature/article/data with a dataSourceId. SFC circulars: e-Distribution search API, clean JSON with reference numbers. Both usable politely, no login. Good start, false confidence duly installed.

~16:40~14:20

IA wall. www.ia.org.hk returns HTTP 403 to the script client. Tried press-release pages directly: 403. Tried a browser user-agent: 403. Even robots.txt fetch disconnected. Decision point: I am not going to engineer around a regulator's access controls for a take-home. IA = designed-for in PRD, documented as not collected, production route = official feed / permission / agreed headless approach. This hurts — insurance & benefits is core GUM business — but a scraper that evades a 403 is worse than an honest gap.

~16:42~14:45

AMCM: pages return an empty shell; lists render via JavaScript. Options: headless browser or find the underlying API. Deferred — MPFA+SFC end-to-end first, AMCM into the ongoing plan. Also noted: AMCM content may not be English-first; prototype is English-only, into limitations it goes.

~16:45~15:10

MPFA press releases returning zero. What's New works with the same payload shape, so I guessed payload variations for ~20 minutes like an idiot. Then read the page markup: data-api-path says /api/feature/pressrelease/data, not the /article/ path I had assumed. Fixed in one line. Lesson, underlined: read the site's own JS/markup before guessing payloads. Also: a feed returning zero must alarm, never pass silently — going into the health-check design.

~16:47~15:40

SFC news API timed out once. Circulars API fine. Decision: circulars only for the prototype; SFC press releases/consultations listed as a coverage gap rather than chased. (Consultations matter — fund authorisation/disclosure — but time is finite.)

~16:50~16:00

Classifier v1 written: routine phrases → Low, subject keywords → High, topic keywords → Medium, reason string on every rating. Ran it over the window. 13 High out of 42. An alert tool that cries High 13 times a quarter is wallpaper. Diagnosis: “circular” itself was a High signal, so every SFC circular was High regardless of subject; “intermediaries” was tagging SFC items as Insurance & benefits (wrong line entirely); chairman's blog on Full Portability rated High on the keyword. Fixes: circular is a format, not an impact; intermediaries ≠ insurance; blogs/events capped at Medium; SFC out-of-scope topics (clearing, IPO/sponsor/bookbuilding, HKEX plumbing) → Low; routine-phrase list expanded from actual titles.

~16:53~16:40

De-duplication bug, the scary one. SFC count dropped 15 → 12 after dedup. Three AML/CFT circulars share a long title prefix and my truncated-title dedup key merged them into one. Silent data loss — exactly what a monitor must never do. Fixed: key on SFC reference number / full normalised title. Added before/after counts to the run log so this class of bug is visible forever.

~16:59~17:10

Full run, 92-day window (20 Sep–21 Dec): MPFA What's New 15 + press releases 15 + intermediaries circulars 1, deduped to 27 (28 Sep–21 Dec); SFC circulars 15 (30 Sep–15 Dec); total 42. Ratings High 5 / Medium 15 / Low 22. Read the five Highs one by one: SFC client-information/data-breach circular (15 Dec), joint HKMA/SFC/IA/MPFA scam warning (2 Dec), MPFA cybersecurity circular (30 Nov), Full Portability commencing 21 Dec (25 Nov), false early-withdrawal measures (28 Sep). Those are the right five. Also noticed the cyber/data cluster across three weeks — the combined view earns its keep.

~17:01~17:40

Hand-labelled all 42 titles myself (High/Medium/Low, GUM-consultant view) and compared. Mine: 5/13/24. Tool: 5/15/22. Exact match 40/42; precision 18/20 = 90%; recall 18/18 on the collected set; all 5 High caught. Two disagreements, both over-calls: HKIDR-DM derivatives investor-ID circulars (30 Sep ×2) rated Medium, I say Low. Traced it: “investor identification” on my in-scope list vetoed the out-of-scope rule. Decision: leave as-run so submitted numbers match submitted files; document the one-line fix. Also wrote the caveats before I could talk myself out of them: title-only labels, I labelled my own tool's output, collected-set recall is not real-world recall.

~17:03~18:15

The fee gap. Press reported MPFA fee-cut proposals on 17 Dec. Searched my 42 items: nothing on fees; latest What's New item is 15 Dec. The single most GUM-relevant topic of the quarter bypassed both feeds I watch. Cannot tell from collected data whether it was published elsewhere on the MPFA site or briefed to press first. This becomes the centrepiece of the backtest missed-items section, plus mitigations: MPFA consultations/speeches pages, a clearly-labelled press watch, and “silence is a signal” topic monitoring. If I bury this, the whole backtest is theatre.

~17:05~18:45

Summary-format decision. Tempting: LLM summaries from titles so the digest reads beautifully. Rejected: model + title only = invented deadlines and obligations. Template summaries that restate title/date/type/rating/reason and point at the original; summarise() left as the documented seam for a source-grounded LLM version in production. Honest and slightly ugly beats fluent and fabricated.

~17:07~19:15

Digest + outputs finalised: alert_digest.html grouped High/Medium/Low with reasons, confidence and human-review flags (7 of 42 flagged: 5 High + 2 low-confidence); announcements.json/csv; run_log.txt with per-source counts. README written: how to run, endpoints, politeness/robots, IA/AMCM limitations, extension points.

~17:09~19:45

Writing: PRD, backtest + ongoing plan, prompt log, this log. Cross-checked every number against announcements.csv and run_log.txt (42 = 27 + 15; 5/15/22; dates). Caught a stale v1 High count in a draft paragraph — fixed. Checked PRD does not claim IA/AMCM coverage or LLM summaries as built. It now doesn't.

~17:12~20:30

Final pass. Open questions for GUM listed for the demo (current checking rota and time, IA feed/permission route, who owns High acknowledgement, client-mapping data). Submission assembled. Late, but everything in it is true and re-runnable.

~17:30

Improvement pass before submission: re-read all documents against the marking weights; fixed inconsistencies I found (Medium digest cadence now weekly everywhere; MPFA feed counts 15+15+1 with 4 overlaps; payback arithmetic 3–5 months; '92-day span' wording); fixed ungrammatical rating reasons in the classifier ('High because it …' → 'High because it concerns …'); added a submission index mapping each deliverable to the assignment table; removed my Chinese recording script from the submission zip (it is for me, not for GUM). Numbers unchanged: 42 items, High 5 / Medium 15 / Low 22, exact match 40/42.

Decisions I would defend, and ones I am unsure about

Defend: not circumventing the IA 403; rejecting title-only LLM summaries; leaving the HKIDR-DM over-calls in the submitted outputs with the fix documented rather than quietly patching after scoring; putting the 17 December fee miss at the centre of the backtest.

Unsure: whether Medium is the right resting place for AML/CFT circulars (compliance-relevant, rarely client-facing — a GUM compliance officer might say Low-with-archive or High-for-compliance-only, which suggests per-audience ratings in the real version); whether twice-daily polling matches actual regulator posting patterns; whether the weekly Medium digest would survive contact with consultants' inboxes or needs to live in Teams.

Next if this were real: IA coverage route agreed with Compliance, AMCM API discovery, MPFA consultations/speeches + press watch, full-text fetch with source-grounded summaries, consultant-labelled evaluation set.
