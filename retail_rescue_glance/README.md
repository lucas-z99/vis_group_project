# Retail Rescue at a Glance

LIS 9721 / CS 9639 group prototype. Six interactive charts on one question:
**which grocery partners and channels should an Ontario food-rescue organization pursue?**

## How to open

Double-click `index.html`, or open it in a browser. There is no build step, no server and no sign-in.
The charts need no internet. Only the source links (opening the original reports) do.

## What is in this folder

| Path | What it is |
| --- | --- |
| `index.html` | The page. All styles and app code are inside it. |
| `data.js` | Every number the page uses, as `window.DATA`. It is loaded with a `<script>` tag (no `fetch`), so the page also works from `file://`. |
| `d3.v7.9.0.min.js` | The D3 charting library (version 7.9.0), kept locally so the page needs no CDN. |
| `data/` | The same data as CSV files, for spreadsheets (table below). |
| `README.md` | This file. |

## The six charts

| # | Chart | Question | Main interaction |
| --- | --- | --- | --- |
| 1 | Partners (network) | Who works with whom? | Year slider and Play; open a chain into its banners |
| 2 | Banners (icicle) | What sits under each company? | Year slider and Play; click to zoom; Stores ↔ Food donated |
| 3 | Trends (lines) | Is donation growing for real? | Tonnes / meals / $; numbered circles mark where a company changed what it counts |
| 4 | Per store (bars) | Who donates most per store? | Total ↔ per grocery store ↔ per programme store |
| 5 | CO₂e (range bars) | How sure is the CO₂e figure? | Drag the emission factor |
| 6 | Disclosure (checklist) | Who discloses what? | Click a cell to see its figures and sources |

Beside each chart, a short panel says what the chart is about: its entities, attributes, the relation between them,
and what it conveys. The **Sources** page lists all reports with links.

## Data

Everything is **real**: figures as printed in public reports and web pages, or plain arithmetic on them (marked COMPUTED).
Nothing is simulated. Hatched marks mean "not reported". Data as of 2026-11-29.

| File | Rows | What it holds |
| --- | --- | --- |
| `data/organizations.csv` | 16 | The 16 organizations: chains, apps, charities and other food retailers. |
| `data/banners.csv` | 31 | The 31 store banners of the four chains, with format and provinces. |
| `data/store_counts.csv` | 271 | Store counts by banner, year and province or Canada, with the quote and link. |
| `data/partnerships.csv` | 22 | The 22 app and charity partnerships drawn in chart 1, with start year, store count and source. |
| `data/chain_year.csv` | 28 | One row per chain and year: food donated (t, meals, $), waste, app tonnes, CO2e. |
| `data/co2_estimates.csv` | 42 | Chart 5 rows: food tonnes and the CO2e estimate at each published factor, plus any published figure. |
| `data/co2_factors.csv` | 3 | The three published CO2e factors (kg CO2e per kg of food). |
| `data/observations.csv` | 559 | All 559 figures in the database: value as printed, period, quote, link and check result. |
| `data/sources.csv` | 90 | The 90 reports and web pages the figures come from, with their URLs. |

Key columns:
- `observations.csv`
  - `value_as_printed`, `quote` and `ref_link`: the figure as printed, the sentence it comes from and a link to the source page.
  - `verification`: whether the figure was found automatically in a saved copy of the source.
  - `preferred = 1`: the figure the charts use when sources overlap.
- `co2_estimates.csv`: estimates are food tonnes × factor. `published_tco2e` is the organization's own figure, where one exists.

Known limits:
- No chain publishes donations by store banner or by province.
- Metro's donation figures cover Ontario and Quebec only.
- Store counts are dated differently by each company: Loblaw in January, Metro at fiscal year-end, Sobeys in May.
