# Retail store locations dataset (Python)

Python loader, coverage report and schema checks for the open sample of 5,000 store locations of 50 retail, restaurant and automotive chains: 3,400 in the United States (34 chains, 49 states, DC and Puerto Rico) and 1,600 in the United Kingdom, Germany, France, Japan, Australia, Spain, Canada, the Netherlands and Italy. Each chain has exactly 100 rows spread evenly through its full store list.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24821445.svg)](https://doi.org/10.5281/zenodo.24821445)

| Copy | Link |
|:|:|
| Zenodo (DOI) | [10.5281/zenodo.24821445](https://doi.org/10.5281/zenodo.24821445) |
| Hugging Face | [Hugging Face dataset](https://huggingface.co/datasets/SpecStreamAI/us-global-retail-store-locations-2026) |
| Kaggle | [Kaggle dataset](https://www.kaggle.com/datasets/specstream/us-global-retail-store-locations-2026) and [store density notebook](https://www.kaggle.com/code/specstream/us-global-retail-store-locations-2026-eda) |
| Full lists | [US store locations](https://specstream.ai/data/store-locations) and [global store locations](https://specstream.ai/data/global-store-locations) on SpecStream |

## Quick start

```bash
pip install -r requirements.txt
python scripts/validate.py          # schema and privacy checks on data/
python scripts/coverage.py          # stores by country, US state, brand and category
```

```python
from retail_locations import load, validate

df = load()                 # this repo's data/ folder
# df = load("huggingface")  # or straight from Hugging Face
# df = load("zenodo")       # or from the Zenodo record
assert validate(df) == []
print(df[df.country_code == "US"].groupby("region").size().sort_values().tail(10))
```

## Columns

`brand`, `address`, `city`, `region`, `postal_code`, `country`, `country_code`, `latitude`, `longitude`, `opening_hours`, `category`, `brand_wikidata_id`, `source_url`, `specstream_list_url`.

Coordinates are filled for the rows outside the US. `source_url` is the brand's own public store page where one exists. `specstream_list_url` points at the full list for that chain.

## What the checks prove

`scripts/validate.py` fails unless the file has exactly 5,000 rows, the 14 columns above, a brand, city and country on every row, no phone column, no email address or phone number in any text cell, coordinates in range and ISO alpha 2 country codes. Every row is a commercial storefront of a chain.

## Chains

```
US: Dollar General, Starbucks, Walmart, McDonald's, Subway, AutoZone, O'Reilly Auto Parts,
CVS Pharmacy, Walgreens, 7-Eleven, Precision Tune Auto Care, Dunkin', Taco Bell, Aldi,
Dollar Tree, Family Dollar, Domino's, Pizza Hut, Wendy's, KFC, Chipotle, The Home Depot,
Lowe's, Target, Kroger, Costco, Publix, Advance Auto Parts, Ace Hardware, PetSmart,
Great Clips, Jiffy Lube, Chick-fil-A, NAPA Auto Parts
Outside the US: Sainsbury's, Greggs, Costa, Lidl, Rewe, Edeka, Carrefour, E.Leclerc,
Mercadona, Tim Hortons, LAWSON, FamilyMart, Woolworths, Coles, Albert Heijn, EuroSpin
```

## Source

Each brand's own store locator as collected by the open All the Places project: US rows from its run of November 14, 2026, other rows from its run of November 28, 2026.

## Full lists for site selection, real estate and underwriting

Every location of a chain in a state, a city or a country, with a source for each row, for example [every Dollar General in Georgia](https://specstream.ai/data/store-locations/brand-in-state/dollar-general/georgia) (1,112 stores). See [retail store locations data](https://specstream.ai/retail-store-locations-data), [commercial insurance underwriting data](https://specstream.ai/commercial-insurance-underwriting-data) and the [SpecStream search API](https://specstream.ai/docs/search-api) for live web search with a source for every result.

## License

Code: MIT. Data in `data/`: CC BY 4.0, cite [10.5281/zenodo.24821445](https://doi.org/10.5281/zenodo.24821445).
