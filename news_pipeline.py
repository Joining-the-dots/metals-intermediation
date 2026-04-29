"""news_pipeline.py — RSS aggregator + entity tagger.

Pulls metals industry RSS feeds, tags each story to firms in companies.json by
name+alias substring match, scores on a deal-trigger taxonomy, writes
news_feed.json.

Run as a scheduled task (e.g. cron or Cowork scheduled-task) every 1-3 hours.

Usage:
  pip install feedparser
  python news_pipeline.py
"""
import json, time, re, sys

try:
    import feedparser
except ImportError:
    print("Run: pip install feedparser --break-system-packages")
    sys.exit(1)

FEEDS = [
    ("Reuters Commodities", "https://www.reuters.com/business/commodities/feed.atom"),
    ("Mining.com", "https://www.mining.com/feed/"),
    ("Mining Weekly", "https://www.miningweekly.com/page/rss"),
    ("Bloomberg Markets — Commodities", "https://feeds.bloomberg.com/markets/commodities/news.rss"),
    ("Caixin Commodities", "https://www.caixinglobal.com/rss/"),
    ("SCMP Business", "https://www.scmp.com/rss/2/feed"),
    ("Argus Metals", "https://www.argusmedia.com/RSS/Metals.aspx"),
    ("LBMA Alchemist", "https://www.lbma.org.uk/alchemist/rss"),
]

DEAL_TRIGGERS = {
    "capex": ["capex", "capital expenditure", "expansion plan", "FID", "feasibility",
              "DFS", "FEED", "construction"],
    "M&A": ["acquires", "acquisition", "merger", "buyout", "takeover", "divest"],
    "debt": ["bond issue", "facility", "RCF", "refinanc", "term loan", "issued debt"],
    "sanctions": ["sanction", "OFAC", "EU sanctions", "blocked"],
    "permit": ["mining permit", "exploration permit", "approval", "license granted"],
    "accident": ["accident", "shutdown", "force majeure", "halt", "suspend"],
    "hedge_loss": ["hedge loss", "derivative loss", "mark-to-market", "margin call"],
    "restructuring": ["chapter 11", "administration", "restructuring", "going concern"],
    "ceo_change": ["CEO", "chief executive", "appointed", "resigns"],
    "sustainability": ["green steel", "DRI", "decarbonis", "net zero", "transition"],
    "esg_finance": ["sustainability-linked", "green bond", "transition finance"],
}


def normalise(s):
    return re.sub(r"\W+", " ", s.lower()).strip()


def main():
    db = json.load(open("../data/companies.json", encoding="utf-8"))
    firm_names = [(c["name"], normalise(c["name"])) for c in db["companies"]]

    feed_items = []
    for source_name, url in FEEDS:
        feed = feedparser.parse(url)
        for entry in feed.entries[:50]:
            title = entry.get("title", "")
            summary = entry.get("summary", entry.get("description", ""))
            link = entry.get("link", "")
            published = entry.get("published", entry.get("updated", ""))
            text = normalise(title + " " + summary)

            tagged_firms = []
            for orig, norm in firm_names:
                if len(norm) > 4 and norm in text:
                    tagged_firms.append(orig)

            tagged_triggers = []
            for trigger, kws in DEAL_TRIGGERS.items():
                for kw in kws:
                    if normalise(kw) in text:
                        tagged_triggers.append(trigger)
                        break

            if tagged_firms or tagged_triggers:
                feed_items.append({
                    "source": source_name,
                    "title": title,
                    "url": link,
                    "published": published,
                    "summary": summary[:400],
                    "firms": tagged_firms,
                    "triggers": list(set(tagged_triggers)),
                })

    feed_items.sort(key=lambda x: x.get("published", ""), reverse=True)

    out = {"metadata": {"built": time.strftime("%Y-%m-%d %H:%M:%S"),
                         "total_items": len(feed_items)}, "items": feed_items}
    with open("../data/news_feed.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"Wrote news_feed.json with {len(feed_items)} items.")


if __name__ == "__main__":
    main()
