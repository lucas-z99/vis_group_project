# Toronto Food Redistribution Explorer (T7)

GRADLIS 9721 / CS 9639 team prototype: a four-screen explorer of a simulated Toronto food-rescue scenario (surplus, unmet demand, completed transfers, and feasible extra matches). This is a simulated case study, not operational data.

## How to open

Double-click `index.html` (or open it in a browser via `file://`). No build step and no local server is required. The page is self-contained vanilla HTML/CSS/JS; it does not load libraries from a CDN. An optional “Open detailed street map” link goes to OpenStreetMap and needs internet; the scenario map itself does not.

## File map

| Path | What it is |
| --- | --- |
| `index.html` | The teammate’s page (CSS and app logic still inline), with the embedded dataset moved out. |
| `data.js` | Scenario data as `window.APP_DATA`. Loaded with `<script src="data.js">` before the main script so `file://` works (no `fetch` of JSON/CSV). |
| `original/T7_Toronto_Food_Redistribution_Explorer.html` | Untouched copy of the uploaded WIP HTML. The chat upload did not preserve the original filename; this name follows the page title. Footer: “Standalone T7 · Version 2”. |
| `original/Toronto_Food_Rescue_Master_Dataset.xlsm` | Untouched copy of the uploaded workbook. The HTML cites `Toronto_Food_Rescue_Master_Dataset.xlsx`; the file we received is macro-enabled `.xlsm`. |

## How `data.js` maps to the spreadsheet

`data.js` is the operational subset already embedded in the HTML, not a full dump of the workbook. Counts and kilogram totals match the Overview sheet (29,196 kg offered, 16,736 requested, 13,416 transferred, 15,780 unallocated, 3,320 unmet).

| `window.APP_DATA` | Spreadsheet sheet | Rows | Fields kept in the page |
| --- | --- | --- | --- |
| `donors` | Donors | 50 | `id`, `type`, `lat`, `lon`, `zone` |
| `receivers` | Receivers | 25 | `id`, `lat`, `lon`, `zone`, `cap`, `cold`, `coldCap` |
| `cats` | Food Categories | 6 | `id`, `name`, `cold`, `perish` |
| `offers` | Donations | 500 | `id`, `donor`, `cat`, `day`, `kg`, `ready`, `by`, `use`, `sent`, `left` |
| `demand` | Demand | 250 | `id`, `receiver`, `cat`, `day`, `kg`, `start`, `end`, `priority`, `got`, `left` |
| `vehicles` | Transport | 15 | `id`, `start`, `end`, `cap`, `cold` |
| `flows` | Transfers | 300 | `id`, `offer`, `request`, `donor`, `receiver`, `cat`, `vehicle`, `day`, `kg`, `pickup`, `delivery`, `km`, `mins` |

Historical identifiers and addresses, FoodGo volunteer fields, offer/demand/transfer status labels, category shelf-window hours, and the Neighbourhoods / Start Here / Overview / Data Dictionary / Sources sheets are in the workbook only. The HTML already anonymizes sites and does not map neighbourhoods (no boundary or site-join data). The shoreline used on the map stays in `index.html` (reference geography, not tabular data).

The `.xlsm` is a Google Sheets export saved as a macro-enabled workbook. It has no `vbaProject.bin` and no VBA macros. Formulas and overview totals still recalculate if quantities change, per the Start Here sheet.
