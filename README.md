US oil refineries ran at 98.2% of capacity in the week to 18 December 2026, the most since New Year 1999. This dataset shows how hard refineries run and how much gasoline, diesel and jet fuel the US uses, every week since 1991.

## What stands out

- **Refineries worked harder in 2026 than in any recent year**, at 94% of capacity on average, against 91% in 2025. The highest week was 100.5%, in August 1998, and the lowest 56%, in February 2021.
- **There are fewer refineries to share the work.** Capacity is 18.0 million barrels a day, down from 19.0 million in July 2020.
- **The US used 6% less gasoline in 2026 than in 2019**: 8.7 million barrels a day against 9.3 million.
- **Jet fuel is nearly back to its 2019 level**, at 1.7 million barrels a day.

## Data

- `data/weekly.csv`: one row per week since February 1991. Amounts are in million barrels a day. A barrel is 42 US gallons (159 litres).

## Caveats

- **Use is worked out, not metered.** The EIA counts fuel leaving refineries, pipelines and terminals and calls it "product supplied". It is [close to consumption](https://www.eia.gov/dnav/pet/TblDefs/pet_cons_wpsup_tbldef2.asp), but one week can be far off when dealers fill or empty their tanks. Look at averages over several weeks.
- **Use can pass 100% of capacity.** Refineries can run above their rated daily figure for a short time.
- **Weekly figures are estimates** from a survey. The EIA's monthly figures are more complete.
- **Fuel use follows the seasons.** Compare a week with the same week a year earlier.
- **Propane starts in April 2004.** Earlier weeks are blank.

## Source and licence

US Energy Information Administration, [Weekly Inputs and Utilization](https://www.eia.gov/dnav/pet/pet_pnp_wiup_dcu_nus_w.htm) and [Weekly Product Supplied](https://www.eia.gov/dnav/pet/pet_cons_wpsup_k_w.htm), weeks to 18 December 2026, retrieved 26 December 2026. US government work in the [public domain](https://www.eia.gov/about/copyrights_reuse.php). We joined the two tables and gave the columns plain names.

See also [US fuel stocks](https://datahub.io/core/us-fuel-stocks), [US gasoline prices](https://datahub.io/core/us-gasoline-prices) and [US oil production](https://datahub.io/core/us-oil-production-weekly).

## Upkeep

Updated weekly: the EIA publishes on Wednesdays, and a job fetches and checks the figures. Figures quoted here and in the chart text are as of 18 December 2026.
