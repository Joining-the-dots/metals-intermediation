# Metals Industry Intermediation Platform

Reference data + UI scaffold for a metals-industry intermediation and financing tool.

## Repository structure

```
.
├── README.md
├── data/
│   ├── companies.json              # 706 firms across precious + base metals (deep-tagged)
│   ├── verified_memberships.json   # 956 firms scraped from official rosters
│   ├── sources.json                # 261 information sources, scored for intermediation relevance
│   ├── metal_uses.json             # primary/secondary uses + demand drivers per metal
│   ├── value_chain.json            # 12 value-chain stages with example players
│   └── raw/                        # raw scraped JSONs from each official roster
│       ├── lbma_members.json
│       ├── lbma_gd_gold_refiners.json
│       ├── lbma_gd_silver_refiners.json
│       ├── lme_clear_members.json
│       ├── lpmcl... (4 firms hardcoded)
│       ├── sbma_members.json
│       ├── sge_main_board_members.json
│       ├── sge_intl_board_members.json
│       ├── jpx_trading_participants.json
│       └── shfe_members.json
├── docs/
│   ├── schema.md                   # data model
│   ├── pages.md                    # UI page hierarchy
│   └── intermediation-pipeline.md  # placeholder for the main work page
└── ui/
    └── index.html                  # single-file React/Tailwind starter UI
```

## Two-tier UI hierarchy

The data in `data/` is **reference / lookup material**. The substantive work — the
intermediation pipeline — lives on its **own dedicated UI page** that will be built next.

UI navigation should reflect this from day one:

```
┌──────────────────────────────────────────────────────────┐
│  ★ Intermediation Pipeline   ← MAIN WORK (built next)     │
│  ────────────────────────────────────────────────────    │
│    Reference                                              │
│    ├─ Companies                                           │
│    ├─ Verified Memberships                                │
│    ├─ Sources                                             │
│    ├─ Metal Uses                                          │
│    └─ Value Chain                                         │
└──────────────────────────────────────────────────────────┘
```

See `docs/intermediation-pipeline.md` for the placeholder spec.

## Data quick reference

| File | Rows | Schema |
|------|------|--------|
| `companies.json` | 706 firms | name, hq_city, hq_country, country_of_operation, bullets, tags[] |
| `verified_memberships.json` | 956 firms | name, hq_country, lbma_category, lbma_type, aliases[], memberships{}, shfe_id |
| `sources.json` | 261 sources | name, type, url, access, region, notes, intermediation_relevance (1-5) |
| `metal_uses.json` | 12 metals | metal, symbol, annual_demand, primary_uses, secondary_uses, demand_drivers |
| `value_chain.json` | 12 stages | id, stage, description, examples |

## Tag taxonomy (for `companies.json`)

Each company has zero or more of:

**Metal-use tags** (32):
`Au-Jewellery`, `Au-Investment`, `Au-CB-Reserves`, `Au-Electronics`,
`Ag-Solar`, `Ag-Electronics`, `Ag-Jewellery`, `Ag-Investment`,
`Pt-Autocat`, `Pt-Jewellery`, `Pt-Hydrogen`, `Pd-Autocat`, `Pd-Electronics`, `Rh-Autocat`,
`Cu-Construction`, `Cu-Grid`, `Cu-Electronics`, `Cu-Transport`, `Cu-Renewable`,
`Al-AutoAero`, `Al-Packaging`, `Al-Construction`, `Al-Electrical`,
`Zn-Galvanising`, `Zn-DieCast`, `Pb-AutoBatt`, `Pb-StationaryBatt`,
`Ni-Stainless`, `Ni-EVBatt`, `Ni-Superalloys`, `Sn-Solder`, `Sn-Tinplate`

**Value-chain tags** (12):
`VC-Mining`, `VC-Concentrate`, `VC-Smelting`, `VC-Refining`, `VC-Vaulting`,
`VC-OTC`, `VC-Clearing`, `VC-Exchange`, `VC-Fab`, `VC-Industrial`,
`VC-Retail`, `VC-Recycling`

Filter intersections give you views like "every Korean Pb-acid maker", "every Indian Cu fabricator", etc.

## Sources for verification

All membership rosters were scraped from these official sites in April 2026:

- LBMA Current Members — https://www.lbma.org.uk/membership/current-membership
- LBMA Good Delivery Gold — https://www.lbma.org.uk/good-delivery/gold-current-list
- LBMA Good Delivery Silver — https://www.lbma.org.uk/good-delivery/silver-current-list
- LPMCL Members — https://www.lpmcl.com/members
- LME Clear Members — https://www.lme.com/clearing/membership/clearing-members
- SBMA Members — https://sbma.org.sg/membership/members/
- SGE Main Board — https://en.sge.com.cn/membership_ListOfMembers_MainBoard
- SGE International Board — https://en.sge.com.cn/membership_ListofMembers_internationalboard
- JPX Trading Participants — https://www.jpx.co.jp/english/rules-participants/participants/list/index.html
- SHFE Members — https://www.shfe.com.cn/eng/services/Members/MemberQuery/

## Local UI preview

```bash
cd ui && python -m http.server 8000
# open http://localhost:8000
```

The `ui/index.html` is a single-file starter that loads data via `fetch('../data/...')`.
