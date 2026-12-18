Bulgaria's annual inflation dipped to 2.1% a month after it joined the euro in January 2026, then climbed to 6.0% by November, against 3.7% in the euro area. Monthly consumer price inflation, measured the same way in every country (the Harmonised Index of Consumer Prices), for all EU countries, the euro area, the EU and other European countries: annual rates from 1997 and price indices from 1996, to November 2026 (coverage varies by country). Each month has the annual rate and a price index for all items and five groups: core (excluding energy, food, alcohol and tobacco), food, energy, non-energy industrial goods and services. A second table gives the date each of the 21 euro area members adopted the euro.

## What stands out

Bulgaria joined the euro on 1 January 2026, and annual inflation at first fell, from 3.5% in December 2025 to 2.1% in February 2026. Then it climbed, to 6.0% in April and 6.0% again in November, against 3.7% in the euro area. In November energy prices were up by nearly a fifth on a year earlier in both Bulgaria and the euro area; Bulgaria's services prices were up 8.6%, against 3.1% across the euro area.

## Data

- `inflation-monthly`: one row per area, month and category, with the annual rate of change (%), the index (2025 = 100) and Eurostat's flags.
- `euro-adoption`: the 21 euro area countries and the date each adopted the euro.

## Coverage and method

Figures come from Eurostat's HICP dataset under the 2026 classification (ECOICOP version 2), which replaced the older series; earlier years are back-calculated, so most observations carry the flag "definition differs". The latest months are flagged estimated and may be revised. Food includes alcohol and tobacco, as in Eurostat's special aggregate. The euro area appears with changing composition (EA) and in fixed compositions (EA19, EA20, EA21); EA21 includes Bulgaria.

Run `python3 scripts/build.py` to rebuild the CSVs from the frozen extract in `archive/` (US rows removed), or `python3 scripts/build.py --download` to fetch a fresh one. This is a frozen snapshot retrieved on 13 December 2026.

## Source and licence

[Eurostat, HICP indices and rates of change, monthly data (prc_hicp_minr)](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table?lang=en). © European Union, 1995–2026. Reused under the [Eurostat copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice), which allows reuse of Eurostat statistical data with attribution, here under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Euro adoption dates from the [European Central Bank](https://www.ecb.europa.eu/euro/intro/html/index.en.html). Compiled by DataHub: DataHub selected six categories, joined the annual rates and indices into one table, added area names and flag labels, and dropped the US series, which Eurostat's notice excludes from its general reuse permission. Eurostat has no responsibility for this compilation.
