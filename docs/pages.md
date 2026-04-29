# UI page hierarchy

## Top-level navigation

```
★ Intermediation Pipeline    ← MAIN WORK (own dedicated page, built next)
─────────────────────────────────────────────────────────────────────
Reference
  ├─ Companies                ← /companies   filter on companies.json
  ├─ Verified Memberships     ← /memberships filter on verified_memberships.json
  ├─ Sources                  ← /sources     filter on sources.json
  ├─ Metal Uses               ← /metals      static reference table
  └─ Value Chain              ← /value-chain static reference table
```

## Reference pages — purpose and design notes

### `/companies`
Primary filtering surface for the 706-firm master DB. Should support:
- Free-text search across name + HQ + bullets
- Multi-select metal-use tag filter
- Multi-select value-chain stage filter
- HQ country filter
- Combinations of the above (AND across filter dimensions, OR within a dimension)
- Detail drawer per company showing all bullets + tags + linked-out sources

### `/memberships`
Verified roster lookup — emphasise that every entry was scraped from an official site.
Filter by:
- Membership flag (LBMA Market Maker, LBMA GD Gold/Silver, LPMCL, LME Clear, SBMA Cat 1/Local/Foreign/Affiliate, SGE Main, SGE Intl, JPX, SHFE)
- HQ country
- Free-text on name + aliases
Show source URL beside each row so users know which roster it came from.

### `/sources`
Information-source directory. Filter by:
- Category (15 options)
- Access (Free / Subscription / etc.)
- Intermediation relevance (1-5)
Sort default by relevance descending.

### `/metals`
Static reference — one card per metal (Au, Ag, Pt, Pd, Rh, Ir/Ru, Cu, Al, Zn, Pb, Ni, Sn) with:
- Annual demand
- Primary / secondary uses
- Demand drivers
Plus a "Companies" deep-link to filter `/companies` by that metal's tags.

### `/value-chain`
Static reference — one card per stage with examples + deep-link to filter `/companies` by VC tag.

## Main page — `/intermediation-pipeline`

See `intermediation-pipeline.md` — placeholder for the substantive deliverable.
This is where the actual intermediation work happens. The reference pages exist to support it.
