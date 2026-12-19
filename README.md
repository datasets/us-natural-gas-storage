How much natural gas is held in underground storage in the Lower 48 US states, by region, every week since 2010, from the US Energy Information Administration's Weekly Natural Gas Storage Report. Stocks fill from April to October and drain over winter; they ranged from 824 billion cubic feet in March 2014 to 4,047 in November 2016, and stood at 3,756 on 11 December 2026.

Updated weekly (see Upkeep).

## What stands out

- **A yearly tide.** Stocks bottom out in March or April and peak in November. In 2026 they rose from 1,818 billion cubic feet in March to 3,882 in mid-November.
- **The cold winter of 2013-14 emptied the stores.** Stocks fell to 824 billion cubic feet at the end of March 2014, the lowest since the series began in 2010; in March 2016, after a mild winter, the low point was 2,468.
- **The record high came in November 2016**, at 4,047 billion cubic feet.
- **South Central holds the most.** The South Central region, which includes the fast-cycling salt caverns of the Gulf Coast, held 1,260 of the 3,756 billion cubic feet on 11 December 2026.

## Data

### data/us-natural-gas-storage.csv

One row per report week (week ending on a Friday) since 1 January 2010: working gas in storage in each of EIA's five regions (East, Midwest, Mountain, Pacific, South Central, with South Central split into salt caverns and other facilities) and the Lower 48 total, in billion cubic feet (Bcf). For scale, the US consumes around 90 billion cubic feet of gas a day on average.

## Caveats

- **Estimates, revised.** EIA's weekly figures are survey estimates and EIA revises past weeks; this file holds the latest estimates in EIA's history file, so a refresh can change old rows.
- **Weeks before 19 June 2015 are derived.** The five-region structure began in November 2015; EIA estimated earlier weeks by reallocating older data (`source` = "derived estimate").
- **Rounding.** Regions are rounded to whole billion cubic feet, so they can differ from the total by a few.
- **Working gas only**: base (cushion) gas that stays in the reservoirs is not included. Alaska and Hawaii are not covered.

## Source and licence

Source: US Energy Information Administration, Weekly Natural Gas Storage Report, history file https://ir.eia.gov/ngs/ngshistory.xls (report page https://ir.eia.gov/ngs/ngs.html).

Licence: public domain, a work of the US federal government (https://www.eia.gov/about/copyrights_reuse.php). Please credit the EIA.

## Upkeep

Updated weekly: a GitHub Actions workflow (`.github/workflows/update.yml`) fetches the history file on Thursday evening and Friday (UTC), after EIA's Thursday release, rebuilds the CSV and commits it after the data gate passes. To run by hand: `sh scripts/fetch.sh && pip install xlrd && python3 scripts/build.py`.
