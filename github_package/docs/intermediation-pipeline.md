# Intermediation Pipeline — main UI page

> **Status: placeholder.** This is where the substantive intermediation/financing-pipeline work
> will live. The reference pages (Companies, Memberships, Sources, Metal Uses, Value Chain)
> exist to support this page, not the other way round.

## Purpose

The reference DBs answer questions like *"who refines silver in India?"* The intermediation
pipeline answers questions like *"who should we approach for [specific deal type] right now,
what's their balance sheet capacity, and what's the path to closing?"*

## Sketch of intended functionality

- Deal pipeline (kanban / table) by stage: prospect → qualified → engaged → mandated → closing
- Per-prospect intel:
  - Counterparty fundamentals (pulled from filings / S&P CapIQ / Wood Mac)
  - Existing financing relationships (pulled from filings + market intel)
  - Sanctions / KYC status (linked to OFAC, OFSI, EU sanctions)
  - Cost-curve position (where on the global cost curve they sit by metal)
  - Recent news (linked to feeds from sources.json)
- Pipeline analytics:
  - Total potential mandates by metal / stage / region
  - Conversion rates
  - Average deal cycle time
- Action queue: tasks owed today, by deal

## Data dependencies

- Reference DBs (companies.json, verified_memberships.json) → counterparty universe
- Sources DB → external intel feeds
- New tables not in this repo yet:
  - `deals.json` — pipeline state per opportunity
  - `intel_feed.json` — daily news / filings tagged to counterparty
  - `relationships.json` — known existing financing relationships
  - `team_assignments.json` — who's owning what

## Build sequence

1. Populate `deals.json` schema + sample data
2. Build kanban + table views
3. Wire counterparty drawer to companies/memberships JSON
4. Add intel feed (news + filings) tied to source URLs
5. Add KYC/sanctions check column with status badges
6. Add cost-curve overlay
7. Add analytics dashboard

This page should feel **operational** — every visit changes state. The reference pages
should feel **referential** — read-only lookups.
