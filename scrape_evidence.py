"""scrape_evidence.py — extends evidence.json by hitting public filings + news.

Modes:
  --source sec      — SEC EDGAR full-text search (10-K, 20-F, 10-Q, 8-K)
  --source asx      — ASX announcements (RSS)
  --source rns      — LSE RNS via Investegate / equivalent
  --source news     — Google News via SerpAPI / direct news sites

Usage:
  python scrape_evidence.py --source sec --firms 100 --out evidence_sec.json

Requires (until egress is open):
  - SEC EDGAR full-text search: efts.sec.gov  (free, no key)
  - ASX RSS: asx.com.au announcement feeds
  - LSE: investegate.co.uk (third party)

This script is a scaffold. Pipe results into the master evidence.json via merge_evidence.py.
"""
import os, json, time, sys, argparse, re
from urllib.parse import quote_plus

try:
    import requests
except ImportError:
    print("Run: pip install requests --break-system-packages")
    sys.exit(1)

KEYWORDS = {
    "hedge": ["commodity derivative", "hedge accounting", "fair value hedge",
              "cash flow hedge", "forward sale", "option contract"],
    "trade_finance": ["pre-export finance", "PXF", "trade finance facility",
                      "letter of credit", "structured trade finance"],
    "offtake": ["offtake agreement", "supply agreement", "long-term sales contract"],
    "streaming_royalty": ["streaming agreement", "royalty agreement",
                          "metals streaming", "Wheaton", "Franco-Nevada", "Triple Flag"],
    "metal_leasing": ["metal loan", "gold loan", "leased metal", "metal leasing",
                      "metal lease facility"],
    "inventory_finance": ["inventory financing", "warehouse receipt",
                          "warrant-backed", "borrowing base"],
    "RCF": ["revolving credit facility", "RCF", "syndicated facility"],
    "M&A_bridge": ["bridge loan", "acquisition financing", "term loan B"],
}


def search_sec(firm, keyword, forms="10-K,20-F,10-Q,8-K"):
    url = ("https://efts.sec.gov/LATEST/search-index"
           f"?q=%22{quote_plus(firm)}%22+%22{quote_plus(keyword)}%22"
           f"&forms={forms}&dateRange=custom&startdt=2022-01-01&enddt=2025-12-31")
    headers = {"User-Agent": "MetalsIntermediation research-bot research@example.com"}
    try:
        r = requests.get(url, headers=headers, timeout=20)
        if r.status_code != 200:
            return []
        data = r.json()
        hits = data.get("hits", {}).get("hits", [])
        out = []
        for h in hits[:5]:
            src = h.get("_source", {})
            out.append({
                "type": "filing",
                "form": src.get("forms", ["?"])[0] if src.get("forms") else "?",
                "filer": src.get("display_names", ["?"])[0] if src.get("display_names") else "?",
                "url": "https://www.sec.gov/Archives/edgar/data/" + src.get("ciks", ["?"])[0].lstrip("0") + "/" + h.get("_id", ""),
                "date": src.get("file_date", ""),
                "snippet_keyword": keyword,
            })
        return out
    except Exception as e:
        print(f"  SEC error for {firm}/{keyword}: {e}")
        return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=["sec", "asx", "rns", "news"], default="sec")
    ap.add_argument("--firms", type=int, default=100, help="Top N firms to query")
    ap.add_argument("--companies-json", default="../data/companies.json")
    ap.add_argument("--evidence-json", default="../data/evidence.json")
    ap.add_argument("--out", default="evidence_scraped.json")
    args = ap.parse_args()

    db = json.load(open(args.companies_json, encoding="utf-8"))
    companies = db["companies"]

    # Pick firms with deep enrichment first; fall back to alpha order.
    enriched = [c for c in companies if c.get("enrichment", {}).get("listing")]
    enriched.sort(key=lambda c: -float(c.get("enrichment", {}).get("market_cap_usd_bn", 0) or 0))
    target_firms = enriched[: args.firms]

    print(f"Scraping {args.source} for {len(target_firms)} firms…")
    out = {}
    for c in target_firms:
        firm = c["name"]
        out[firm] = []
        for ev_type, kws in KEYWORDS.items():
            for kw in kws[:2]:
                if args.source == "sec":
                    hits = search_sec(firm, kw)
                    for h in hits:
                        h["evidence_type"] = ev_type
                        out[firm].append(h)
                    time.sleep(0.2)  # be polite to SEC
        print(f"  {firm}: {len(out[firm])} hits")

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"metadata": {"source": args.source, "scraped": "now"},
                   "firms": out}, f, indent=2, ensure_ascii=False)
    print(f"Saved → {args.out}")


if __name__ == "__main__":
    main()
