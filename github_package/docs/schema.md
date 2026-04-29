# Data schema

## `data/companies.json`

```json
{
  "metadata": {
    "version": "v3",
    "built": "2026-04-28",
    "total_companies": 706,
    "total_use_tags": 32,
    "total_vc_tags": 12
  },
  "use_labels": { "Au-Jewellery": "Gold — Jewellery & Retail", ... },
  "vc_labels": { "VC-Mining": "Value Chain — Mining & Exploration", ... },
  "companies": [
    {
      "name": "Chow Tai Fook Jewellery Group",
      "hq_city": "Hong Kong",
      "hq_country": "Hong Kong",
      "country_of_operation": "Greater China",
      "bullets": [
        "Largest jewellery retailer in Greater China by store count.",
        "SGE main board; HKEX-listed."
      ],
      "tags": ["Au-Jewellery", "Pt-Jewellery", "VC-Retail"]
    }
  ]
}
```

## `data/verified_memberships.json`

```json
{
  "metadata": { "version": "v1", "total_firms": 956 },
  "firms": [
    {
      "name": "JPMorgan Chase Bank, N.A.",
      "hq_country": "USA",
      "lbma_category": "Market Maker",
      "lbma_type": "Bank",
      "aliases": ["JP Morgan Chase Bank, N.A. London Branch"],
      "memberships": {
        "LBMA Member": true,
        "LBMA Market Maker": true,
        "LPMCL Clearing": true,
        "LME Clear": true
      },
      "shfe_id": ""
    }
  ]
}
```

## `data/sources.json`

```json
{
  "metadata": { "total_sources": 261 },
  "categories": [
    {
      "name": "News - Trade Press",
      "sources": [
        {
          "name": "S&P Global Commodity Insights (Platts)",
          "type": "Specialist commodities news + price assessments",
          "url": "https://www.spglobal.com/commodityinsights/en/",
          "access": "Subscription",
          "region": "Global",
          "notes": "The largest assessed-price publisher for metals.",
          "intermediation_relevance": 5
        }
      ]
    }
  ]
}
```

`intermediation_relevance` scores:
- **5** — critical (must-have for KYC, cost curves, counterparty intel)
- **4** — high (load-bearing for credit, sourcing, counterparty discovery)
- **3** — medium (good for monitoring, not always primary input)
- **2** — low (nice-to-have background)
- **1** — marginal (specialty / completeness only)

## `data/metal_uses.json` and `data/value_chain.json`

See those files directly — schema is small and self-explanatory.
