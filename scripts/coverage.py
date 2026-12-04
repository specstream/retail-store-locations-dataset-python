"""Store coverage by US state, by brand and by country: python scripts/coverage.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from retail_locations import load  # noqa: E402

df = load()
us = df[df.country_code == "US"]
print("Stores by country")
print(df.country.value_counts().to_string(), "\n")
print("Top 15 US states by stores in the sample")
print(us.region.value_counts().head(15).to_string(), "\n")
print("States reached by each US chain (100 stores each)")
print(us.groupby("brand").region.nunique().sort_values(ascending=False).to_string(), "\n")
print("Category by country")
print(df.pivot_table(index="category", columns="country_code", values="brand", aggfunc="count", fill_value=0).to_string())
