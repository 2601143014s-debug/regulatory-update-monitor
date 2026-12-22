AI Prompt Log

How AI was used to build the Regulatory Update Monitor  ·  21 December 2026  ·  Paraphrased from the working session; kept / changed / rejected noted honestly

Ground rules I set myself: AI could help me read, search, draft and code, but every factual claim about a regulator, every number in the submission, and every rating rule had to be checked against a source I could point to. Where the AI suggested something I could not verify, or something that would have made the prototype look better than it is, I rejected it — three of those rejections are marked ★ below, because they are probably the most useful entries in this log. Prompts are paraphrased rather than pasted verbatim; the session was a long, messy back-and-forth, and a tidied transcript would misrepresent it. The work-in-progress log has the timestamps.

#

What I asked (paraphrase)

What the AI gave back

Kept / changed / rejected — and why

1

Read the assignment and business pack. What is actually being marked, and where would a candidate most easily fool themselves?

Summary of the five parts and marking weights (thinking/detail 35, prototype 20, time saved 15, business understanding 15, AI judgment 10, English 5); flagged that Part 4 backtest honesty and the prompt/WIP logs carry disproportionate weight.

KEPT as the plan of attack. It changed my sequencing: build the collector early (it is the long pole), write the logs as I go, and reserve time for the backtest write-up rather than polishing the digest HTML.

2

For each regulator (IA, MPFA, SFC, AMCM), where are announcements/circulars published, and is there a feed or API behind the page?

Candidate source pages per regulator; suggestion to inspect the pages' network calls / embedded JSON rather than scrape rendered HTML; MPFA and SFC both turned out to have JSON endpoints their own pages call.

KEPT the approach, verified each endpoint myself. This is the single most valuable technical steer of the session: MPFA What's New + press releases and SFC circulars are all clean JSON. Source list in the PRD/README is the verified version, not the AI's first guess.

3

The IA site returns HTTP 403 to my script, even with a browser user-agent, and robots.txt fetch disconnects. How do I get IA press releases?

Options ranging from headless browser with realistic fingerprinting, to rotating user-agents / slower polling, to checking for an official feed or email subscription, to documenting the block and moving on.

★ REJECTED the circumvention options. A regulator returning 403 to automated access is a boundary, not a puzzle; engineering around it for a take-home — and worse, for a production tool GUM would rely on — risks breaching the site's terms and poisoning a regulator relationship GUM needs. KEPT: document it plainly, design for IA in the PRD, propose feed/permission/headless-with-knowledge as the production route. Cost: Insurance & benefits has no automated coverage in the prototype. I would rather submit that gap honestly than a scraper that pretends otherwise.

4

AMCM announcement pages come back as an empty shell. Why, and what are my options?

Explanation: JavaScript-rendered lists; options were headless browser, or finding the underlying API the page calls (as with MPFA/SFC), plus a note that AMCM content may be Chinese/Portuguese-first.

KEPT the diagnosis; DEFERRED the fix. With limited time, MPFA+SFC working end-to-end beat four regulators half-working. AMCM is in the ongoing plan with the API-discovery route first. The language point went into limitations — I had not thought about it.

5

Design the relevance/impact classifier: business lines MPF / ORSO / Insurance & benefits / Macau; impact High/Medium/Low with a reason.

Keyword-signal design: routine phrases → Low; subject signals (fees, portability, conduct, data breach…) → High; topic signals → Medium; every rating carries its triggering signal as the reason string. Also suggested treating “circular” and “intermediaries” as High signals.

KEPT the architecture and the reason-string requirement — auditability is a feature, not a nicety. CHANGED/REJECTED two signals after seeing output (next rows).

6

(After first run) 13 of 42 items are High. That can't be right for an alert tool. What's inflating it?

Diagnosis: “circular” as a High signal fires on every SFC circular regardless of subject; “intermediaries” likewise, and also mis-tags SFC items as Insurance & benefits; a chairman's blog about Full Portability rated High on the portability keyword.

★ REJECTED the AI's original “circular = High” suggestion (my row 5 mistake for accepting it uncritically). Fix: a circular is a format, not an impact level — High requires a subject signal; “intermediaries” removed as an insurance tag; blogs/events capped at Medium. High count went 13 → 5, and the 5 are defensible one by one. Lesson recorded in the backtest: never accept a classifier design without looking at its output distribution.

7

SFC went from 15 items to 12 after de-duplication and three AML circulars vanished. Find the bug.

Found it: de-duplication key used a truncated title; the three AML/CFT circulars share a long common prefix (“Circular to Licensed Corporations, SFC-licensed Virtual Asset Service Providers and Associated Entities – Anti-Money Laundering…”) and collided.

KEPT the diagnosis, fixed by keying on SFC reference number / full normalised title, and added before/after counts to the run log. This was the session's best catch — silent data loss is the worst failure mode for a monitor, and I would not have spotted 15→12 without counting.

8

MPFA press releases return zero items but What's New works. Same payload shape — what differs?

Hypotheses: wrong endpoint path, wrong data-source ID, year filter. Suggested reading the page's own markup/JS for the endpoint the site itself uses.

KEPT the method. The page carried a data-api-path attribute: press releases use /api/feature/pressrelease/data, not the /article/ path I had guessed. Zero-result feeds now treated as alarms in the ongoing plan. (Payload guessing wasted ~20 minutes; reading the site's own JS/markup first is now my default.)

9

Write the summaries with an LLM so the digest reads like a consultant wrote it — what changed, who it affects, what to do.

A prompt template that would generate fluent three-part summaries from the announcement title (the prototype does not fetch full text), plus the option to fetch PDFs and summarise those.

★ REJECTED title-only LLM summaries. A model given only “Circular to intermediaries — Heightening vigilance against cybersecurity risks” will invent plausible specifics — deadlines, obligations, affected parties — that GUM staff might act on. That is the one failure this tool must never have. KEPT instead: honest template summaries that restate title/date/type/rating and say “read the original”, with summarise() as a single documented seam where an LLM can be inserted in production once full text is fetched, output is schema-constrained, and every claim must carry a supporting quote from the source (backtest §7.4). Fluency is not worth fabricated regulatory detail.

10

Two SFC derivatives investor-ID circulars (HKIDR-DM) rated Medium; I think they're Low for GUM. Trace why.

Trace: “investor identification” was on my SFC in-scope list, vetoing the out-of-scope rule; fallback “circular with no signal → Medium + human skim” then fired, with low confidence and review flag.

KEPT the trace; left the behaviour as-run in the submitted outputs so the backtest numbers match the files, and documented the one-line fix (drop/scope “investor identification”) as first improvement. Changing the code after scoring, without re-scoring, would have made the metrics fiction.

11

Press reported MPFA fee-cut proposals on 17 Dec but nothing in my feeds mentions fees. Did I miss a feed, or did it bypass them?

Checked collected items: latest What's New 15 Dec, no fee item anywhere in 42. Could not determine from collected data whether it was published elsewhere on the MPFA site, briefed to press first, or both; suggested widening to consultations/speeches and adding a labelled press watch.

KEPT, including the “cannot determine” part. This became the centrepiece of the backtest's missed-items section rather than a footnote. An AI (or a candidate) that explains away its biggest miss is not to be trusted with a monitoring tool.

12

Structure the PRD (max 4 pages): users, sources, relevance, summary format, impact/alert rules, success measures, risks, human checks, assumptions.

A section outline mapping one-to-one onto the assignment's required contents, with assumptions as a table (assumption / how I would check it) and alert rules as a routing table.

KEPT the structure, rewrote the content against what the prototype actually does — an early draft described IA/AMCM coverage and LLM summaries as if built; I cut both back to “designed, not built” so the PRD and prototype cannot contradict each other.

13

Draft the backtest metrics section: precision/recall from my hand labels.

Clean metrics table (precision 90%, recall 100%, exact match 40/42) with a confident framing.

CHANGED substantially. The numbers stayed; the framing did not. Added the caveats the draft omitted: title-only labels, author-labelled, collected-set recall ≠ real-world recall, n=42. A 100% recall claim for a tool that missed the quarter's biggest MPF story and two whole regulators would have been misleading even though it is arithmetically true on the collected set.

14

Sanity-check the whole submission for internal consistency: do PRD, backtest, logs, README and prototype outputs agree?

Cross-checked counts (42 = 27 MPFA + 15 SFC; High 5 / Medium 15 / Low 22), dates, and claims about IA/AMCM/LLM status across documents.

KEPT. Two inconsistencies caught and fixed before submission (a stale High count from the v1 classifier in a draft paragraph; digest header wording). Final numbers in every document trace to announcements.csv / run_log.txt.

15

Improvement pass: re-read everything against the marking weights (thinking 35 / prototype 20 / time saved 15 / business 15 / AI judgment 10 / English 5). What is inconsistent, ungrammatical or missing?

Found: Medium digest described as daily in the PRD but weekly in the backtest/demo; MPFA sub-feed counts that did not add up across documents; payback arithmetic off by a month; ungrammatical classifier reasons ('High because it client-data…'); no submission index; my Chinese recording script inside the zip.

KEPT the fixes, all documented in the WIP log. No numbers changed. This row is the honest version of row 14: the first consistency check missed things, which is itself the lesson — cross-checking needs a second pass with fresh eyes, ideally not the author's.

What I would do differently with AI next time

Look at output distributions before accepting any classifier design (row 6). The AI's design was reasonable-sounding and wrong in a way only the data showed.

Ask for the failure modes up front: “how could this silently lose items?” would have surfaced the de-duplication and zero-feed risks before they bit (rows 7–8).

Keep the rejection rule explicit from the start: no generated factual content about a regulation without source text in hand (row 9). It is easier to hold a line drawn before deadline pressure than during it.

No client or personal data was used at any point; all sources are the regulators' public websites, per the assignment rules.
