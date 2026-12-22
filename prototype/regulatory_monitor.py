#!/usr/bin/env python3
"""
Regulatory Update Monitor - prototype for GUM (Junior AI PM take-home).

Collects public announcements from two Hong Kong regulators:
  * MPFA  - "What's New" JSON feed behind https://www.mpfa.org.hk/en/whats-news
            plus the MPF intermediaries circulars page (server-rendered HTML)
  * SFC   - circulars search API behind
            https://apps.sfc.hk/edistributionWeb/gateway/EN/circular

IA (www.ia.org.hk) returned HTTP 403 to this client during development and
AMCM requires JavaScript; both are designed for in the PRD but not collected
by this prototype. See README.md.

No paid API key is needed. Summaries are extractive/template-based so the
prototype runs offline of any LLM; `summarise()` is the single seam where an
LLM call can replace the template in production (see PRD section 5).

Politeness: descriptive User-Agent, >=1.5s between requests, public pages
only, no login, no personal data. MPFA robots.txt allows crawling; SFC
robots.txt disallows only unrelated paths (/dod/, /publicregWeb/, ...).

Usage:
    python3 regulatory_monitor.py                 # last 92 days, write outputs
    python3 regulatory_monitor.py --days 30
    python3 regulatory_monitor.py --outdir output
Outputs (in --outdir, default ./output):
    announcements.json   every collected item with tags, rating, summary
    alert_digest.html    human-readable digest grouped by impact
    run_log.txt          what was fetched, counts, failures
"""
import argparse, csv, html, json, re, sys, time, urllib.request, urllib.error
from datetime import date, datetime, timedelta
from pathlib import Path

UA = {"User-Agent": "GUM-Regulatory-Monitor-Prototype/0.1 (+public-data research; contact via candidate)",
      "Accept-Language": "en-HK,en;q=0.9"}
DELAY = 1.5  # seconds between requests
LOG = []

def log(msg):
    line = f"[{datetime.now().isoformat(timespec='seconds')}] {msg}"
    LOG.append(line); print(line)

def fetch(url, payload=None, referer=None):
    headers = dict(UA)
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
        headers["X-Requested-With"] = "XMLHttpRequest"
    if referer:
        headers["Referer"] = referer
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def clean_title(t):
    t = re.sub(r"<[^>]+>", "", t or "")
    return re.sub(r"\s+", " ", html.unescape(t)).strip(" -–\r\n")

# ---------------------------------------------------------------- collectors
MPFA_FEEDS = [
    ("What's New", "{DB49FC65-943F-4039-9825-FB0D1871AC44}",
     "https://www.mpfa.org.hk/en/whats-news", "/api/feature/article/data"),
    ("Press releases", "{FDB292CA-7C79-43B7-A40B-D546423BBF74}",
     "https://www.mpfa.org.hk/en/info-centre/press-releases",
     "/api/feature/pressrelease/data"),
]

def collect_mpfa_feed(cutoff, source_page, data_source_id, referer, api_path):
    """MPFA article-listing feed. The pages are Sitecore components; the JSON
    endpoint and payload shape were read from the site's own JS."""
    url = "https://www.mpfa.org.hk" + api_path
    items, total_seen = [], 0
    for page in range(6):  # safety cap; normally stops at cutoff
        payload = {"dataSourceId": data_source_id,
                   "pageSize": 30, "totalItemCount": total_seen,
                   "currentLanguage": "en", "year": None, "keyword": ""}
        raw = fetch(url, payload, referer=referer)
        news = json.loads(raw).get("news", [])
        if not news:
            break
        total_seen += len(news)
        oldest = None
        for n in news:
            d = datetime.strptime(n["date"], "%d/%m/%Y").date()
            oldest = d
            if d >= cutoff:
                link = n.get("url") or ""
                items.append({
                    "regulator": "MPFA", "source_page": source_page,
                    "date": d.isoformat(), "title": clean_title(n["title"]),
                    "url": ("https://www.mpfa.org.hk" + link) if link.startswith("/") else link,
                    "doc_type": guess_doc_type(link, n["title"]),
                })
        log(f"MPFA {source_page} page {page}: {len(news)} rows, oldest {oldest}")
        if oldest and oldest < cutoff:
            break
        time.sleep(DELAY)
    return items

def collect_mpfa_circulars(cutoff):
    """MPF intermediaries circulars page is server-rendered: 'DD/MM/YYYY: title'
    followed by a PDF link."""
    url = "https://www.mpfa.org.hk/en/supervision/mpf-intermediaries/circulars"
    page = fetch(url).decode("utf-8", "ignore")
    items = []
    pattern = re.compile(
        r"(\d{2}/\d{2}/\d{4}):(?:&nbsp;|\s)*(.{5,220}?)\s*(?:&nbsp;|\s)*<img", re.S)
    links = re.findall(r'href="([^"]*cir-(\d{8})[^"]*\.pdf)"', page)
    link_by_date = {}
    for href, ymd in links:
        link_by_date.setdefault(ymd, href)
    for m in pattern.finditer(page):
        d = datetime.strptime(m.group(1), "%d/%m/%Y").date()
        if d < cutoff:
            continue
        href = link_by_date.get(d.strftime("%Y%m%d"), "")
        items.append({
            "regulator": "MPFA", "source_page": "MPF intermediaries circulars",
            "date": d.isoformat(), "title": clean_title(m.group(2)),
            "url": ("https://www.mpfa.org.hk" + href) if href.startswith("/") else (href or url),
            "doc_type": "Circular",
        })
    log(f"MPFA circulars page: {len(items)} circulars since {cutoff}")
    return items

def collect_sfc_circulars(cutoff):
    """SFC e-Distribution circulars search API (same call the public page makes)."""
    url = "https://apps.sfc.hk/edistributionWeb/api/circular/search"
    items = []
    for page_no in range(8):
        payload = {"lang": "EN", "category": None, "postDocType": None,
                   "year": cutoff.year if page_no == 0 else "all",
                   "pageNo": page_no, "pageSize": 30,
                   "sort": {"field": "issueDate", "order": "desc"}}
        # year filter: query current year first; backtest window may cross years
        raw = fetch(url, payload, referer="https://apps.sfc.hk/edistributionWeb/gateway/EN/circular")
        data = json.loads(raw)
        rows = data.get("items", [])
        if not rows:
            break
        oldest = None
        for r in rows:
            d = datetime.fromisoformat(r["releasedDate"]).date()
            oldest = d
            if d >= cutoff:
                items.append({
                    "regulator": "SFC", "source_page": "Circulars (e-Distribution)",
                    "date": d.isoformat(), "title": clean_title(r["title"]),
                    "url": f"https://apps.sfc.hk/edistributionWeb/gateway/EN/circular/doc?refNo={r['refNo']}",
                    "doc_type": "Circular", "ref_no": r["refNo"],
                })
        log(f"SFC circulars page {page_no}: {len(rows)} rows (total {data.get('total')}), oldest {oldest}")
        if oldest and oldest < cutoff:
            break
        time.sleep(DELAY)
    return items

def guess_doc_type(link, title):
    s = (link + " " + title).lower()
    if "press-release" in s: return "Press release"
    if "circular" in s: return "Circular"
    if "consultation" in s: return "Consultation"
    if "fund-price" in s or "prescribed-savings" in s: return "Routine data update"
    if "blog" in s: return "Blog / speech"
    if "corporate-events" in s: return "Event / outreach"
    return "Announcement"

# ------------------------------------------------- relevance / impact rules
# Transparent keyword rules. Every rating carries its reason so a human
# reviewer can disagree quickly - that auditability is a design requirement,
# not an implementation detail (PRD sections 4-6).
ROUTINE = ["fund prices have been uploaded", "prescribed savings rate",
           "office hours", "statistics", "annual report", "blog",
           "visits ", "promote empf", "seminar",
           "rehearsal", "infrastructure migration", "survey 2026",
           "joint product survey", "appointment of chief executive",
           "thematic workshop", "elected as", "global forum",
           "statistical digest", "encourages employers"]
HIGH_SIGNALS = {
    "fee": "changes what members/clients pay",
    "portability": "changes how members can move MPF benefits",
    "contribution": "touches contribution obligations",
    "conduct": "sets conduct expectations for intermediaries",
    "disciplinary": "enforcement signal for intermediary conduct",
    "sanction": "enforcement signal",
    "consultation": "consultation window - response deadline applies",
    "guideline": "new or revised guideline to comply with",
    "circular": "circular addressed to regulated firms/intermediaries",
    "cybersecurity": "cybersecurity expectations for firms handling client data",
    "data breach": "client-data protection duties",
    "protection of client": "client-data protection duties",
    "early withdrawal": "fraud/early-withdrawal controls affecting members",
    "false": "fraud-control measures affecting members",
    "scam": "scam/fraud warning clients may ask about",
    "fraud": "fraud warning clients may ask about",
    "phishing": "phishing warning clients may ask about",
    "empf": "eMPF platform change affecting administration",
    "default investment": "DIS fund rules affect default members",
    "orso": "ORSO scheme rules",
    "intermediar": "directly addresses intermediaries",
}
MEDIUM_SIGNALS = ["mpf", "retirement", "pension", "fund", "investment",
                  "insurance", "benefit", "employer", "member", "trustee",
                  "aml", "anti-money laundering", "fatf", "sanctions",
                  "product", "disclosure", "annuity", "voluntary"]

def business_lines(item):
    t = item["title"].lower(); lines = []
    if item["regulator"] == "MPFA" or any(k in t for k in
            ["mpf", "provident fund", "empf", "portability", "contribution"]):
        lines.append("MPF")
    if "orso" in t or "occupational retirement" in t:
        lines.append("ORSO")
    if item["regulator"] == "IA" or any(k in t for k in
            ["insurance", "annuity", "employee benefit"]):
        lines.append("Insurance & benefits")
    if item["regulator"] == "AMCM" or "macau" in t or "macao" in t:
        lines.append("Macau")
    if item["regulator"] == "SFC" and not lines:
        lines.append("MPF (via funds/investment)")  # SFC matters to GUM mainly via MPF funds
    return lines or ["General / watch"]


# SFC topics with no plausible GUM client impact: market plumbing / listings.
SFC_OUT_OF_SCOPE = ["clearing", "sponsor work", "bookbuilding", "ipo",
                    "dual listing", "derivatives market", "hkex",
                    "uncertificated securities", "virtual asset"]
SFC_IN_SCOPE = ["fund", "unit trust", "mutual fund", "client information",
                "data breach", "anti-money laundering", "fatf", "conduct",
                "disclosure", "product", "investor identification"]

def classify(item):
    t = item["title"].lower()
    lines = business_lines(item)
    routine = [r for r in ROUTINE if r in t]
    high = [(k, v) for k, v in HIGH_SIGNALS.items() if k in t]
    medium = [k for k in MEDIUM_SIGNALS if k in t]
    # A circular is a format, not an impact level. It only raises priority
    # when its subject touches GUM lines (handled by HIGH_SIGNALS topics).
    high = [(k, v) for k, v in high if k not in ("circular", "intermediar", "empf")]
    if "empf" in t and any(k in t for k in ["launch", "commence", "effective", "new service", "enquiry service"]):
        high.append(("empf launch", "eMPF service change affecting administration"))
    is_blog_or_event = item["doc_type"] in ("Blog / speech", "Event / outreach") or "blog" in t or "visits " in t
    sfc_out = item["regulator"] == "SFC" and any(k in t for k in SFC_OUT_OF_SCOPE) \
        and not any(k in t for k in SFC_IN_SCOPE)
    if sfc_out:
        rating, relevant = "Low", False
        reason = "SFC market-infrastructure/listing topic with no clear MPF-fund or client-advice impact for GUM."
        confidence = "medium"
    elif routine and not high:
        rating, relevant = "Low", False
        reason = f"Routine/recurring item ({routine[0]}); no rule change indicated in title."
        confidence = "high"
    elif high and is_blog_or_event:
        # A blog about a big reform is a signal, not the rule itself: cap at
        # Medium so High stays reserved for operative documents.
        rating, relevant = "Medium", True
        reason = "Important topic (" + "; ".join(sorted({v for _, v in high})[:2]) + \
                 ") but this is commentary/outreach, not the operative rule - track, do not escalate yet."
        confidence = "medium"
    elif high:
        rating, relevant = "High", True
        reason = "High because it concerns " + "; ".join(sorted({v for _, v in high})[:3]) + "."
        confidence = "high"
    elif medium or item["doc_type"] == "Circular":
        rating, relevant = "Medium", True
        reason = ("Relevant topic (" + ", ".join(medium[:3]) + ") but title shows no immediate rule/deadline change."
                  if medium else "Circular with no strong GUM topic signal in title; human skim to confirm.")
        confidence = "medium" if medium else "low"
    else:
        rating, relevant = "Low", False
        reason = "No GUM business-line signal in title; keep for weekly skim only."
        confidence = "low"
    needs_review = rating == "High" or confidence == "low"
    return {"business_lines": lines, "impact": rating, "relevant": relevant,
            "impact_reason": reason, "confidence": confidence,
            "needs_human_review": needs_review}

OWNER = {"MPF": "MPF consultants + Compliance", "ORSO": "ORSO consultants + Compliance",
         "Insurance & benefits": "Benefits consultants + Compliance",
         "Macau": "Consultants with Macau clients", "General / watch": "DoE (skim)"}

def summarise(item, c):
    """Plain-English template summary. Production seam: replace with an LLM
    call constrained to the source text, keeping the same output fields and
    the 'read the original' link (PRD section 5)."""
    lines = ", ".join(c["business_lines"])
    owner = OWNER.get(c["business_lines"][0], "DoE")
    if c["impact"] == "High":
        action = f"{owner} to read the original within one business day and decide if clients need to be told."
    elif c["impact"] == "Medium":
        action = f"{owner} to skim in the weekly digest; escalate only if a deadline or client impact appears."
    else:
        action = "No action; archived for search. Included so nothing is silently dropped."
    summary = (f"{item['regulator']} published \"{item['title']}\" on {item['date']} "
               f"({item['doc_type'].lower()}). Tagged {lines}; rated {c['impact']}. "
               f"{c['impact_reason']}")
    return summary, action

# ------------------------------------------------------------------- outputs
def write_digest(items, path, generated):
    groups = {k: [i for i in items if i["impact"] == k] for k in ("High", "Medium", "Low")}
    colour = {"High": "#b3261e", "Medium": "#b26a00", "Low": "#5f6368"}
    rows = []
    for level in ("High", "Medium", "Low"):
        rows.append(f"<h2 style='color:{colour[level]}'>{level} impact "
                    f"({len(groups[level])})</h2>")
        if not groups[level]:
            rows.append("<p><em>Nothing at this level in the window.</em></p>")
        for i in groups[level]:
            review = " · <strong>human review</strong>" if i["needs_human_review"] else ""
            rows.append(
                f"<article style='border:1px solid #dadce0;border-left:6px solid {colour[level]};"
                f"border-radius:8px;padding:12px 16px;margin:10px 0'>"
                f"<div style='color:#5f6368;font-size:13px'>{i['date']} · {i['regulator']} · "
                f"{html.escape(i['doc_type'])} · {html.escape(', '.join(i['business_lines']))}"
                f" · confidence {i['confidence']}{review}</div>"
                f"<h3 style='margin:6px 0'><a href='{html.escape(i['url'])}'>"
                f"{html.escape(i['title'])}</a></h3>"
                f"<p style='margin:4px 0'>{html.escape(i['summary'])}</p>"
                f"<p style='margin:4px 0'><strong>Suggested action:</strong> "
                f"{html.escape(i['suggested_action'])}</p></article>")
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Regulatory alert digest - GUM prototype</title></head>
<body style="font-family:Arial,Helvetica,sans-serif;max-width:880px;margin:24px auto;padding:0 16px;color:#202124">
<h1>Regulatory alert digest</h1>
<p>Generated {generated} · {len(items)} announcements · sources: MPFA What's New + MPF
intermediaries circulars, SFC circulars. IA/AMCM not yet collected (see README).
Summaries are template-generated from titles and must be checked against the
linked original before any client use.</p>
{''.join(rows)}
<footer style="color:#5f6368;font-size:13px;margin-top:24px">Prototype output.
Ratings are rule-based and explainable; a human reviewer confirms every High
item before it reaches consultants or clients.</footer></body></html>"""
    Path(path).write_text(doc, encoding="utf-8")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=92, help="look-back window (default 92 = ~3 months)")
    ap.add_argument("--outdir", default=str(Path(__file__).parent / "output"))
    args = ap.parse_args()
    cutoff = date.today() - timedelta(days=args.days)
    outdir = Path(args.outdir); outdir.mkdir(parents=True, exist_ok=True)
    log(f"Window: {cutoff} to {date.today()} ({args.days} days)")

    collected, failures = [], []
    jobs = [(f"MPFA {name}",
             (lambda c, n=name, d=ds, r=ref, a=api: collect_mpfa_feed(c, n, d, r, a)))
            for name, ds, ref, api in MPFA_FEEDS]
    jobs += [("MPFA circulars", collect_mpfa_circulars),
             ("SFC circulars", collect_sfc_circulars)]
    for name, fn in jobs:
        try:
            got = fn(cutoff); collected += got
            log(f"{name}: {len(got)} items in window")
        except Exception as e:  # keep going: one source down must not kill the digest
            failures.append(f"{name}: {type(e).__name__}: {e}")
            log(f"{name} FAILED: {type(e).__name__}: {e}")
        time.sleep(DELAY)

    # De-duplicate: same regulator + normalised title (joint releases repeat).
    seen, items = set(), []
    for i in sorted(collected, key=lambda x: x["date"], reverse=True):
        key = (i["regulator"], i.get("ref_no") or re.sub(r"[^a-z0-9]", "", i["title"].lower()))
        if key in seen:
            continue
        seen.add(key)
        c = classify(i); summary, action = summarise(i, c)
        items.append({**i, **c, "summary": summary, "suggested_action": action})

    generated = datetime.now().strftime("%Y-%m-%d %H:%M")
    (outdir / "announcements.json").write_text(
        json.dumps({"generated": generated, "window_start": str(cutoff),
                    "failures": failures, "items": items}, indent=2, ensure_ascii=False),
        encoding="utf-8")
    with open(outdir / "announcements.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["date", "regulator", "doc_type", "title",
            "business_lines", "impact", "relevant", "confidence", "needs_human_review",
            "impact_reason", "url"], extrasaction="ignore")
        w.writeheader()
        for i in items:
            w.writerow({**i, "business_lines": "; ".join(i["business_lines"])})
    write_digest(items, outdir / "alert_digest.html", generated)
    (outdir / "run_log.txt").write_text("\n".join(LOG) + "\n", encoding="utf-8")

    by = {}
    for i in items:
        by.setdefault(i["regulator"], []).append(i)
    for reg, lst in sorted(by.items()):
        log(f"{reg}: {len(lst)} items, {min(x['date'] for x in lst)}..{max(x['date'] for x in lst)}, "
            f"High={sum(x['impact']=='High' for x in lst)} "
            f"Medium={sum(x['impact']=='Medium' for x in lst)} "
            f"Low={sum(x['impact']=='Low' for x in lst)}")
    log(f"TOTAL {len(items)} items -> {outdir}")
    if failures:
        log("Failures: " + "; ".join(failures))
    return 0 if items else 1

if __name__ == "__main__":
    sys.exit(main())
