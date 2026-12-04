"""Read the sample from this repo, from Hugging Face or from Zenodo."""
from pathlib import Path

import pandas as pd

COLUMNS = [
    "brand", "address", "city", "region", "postal_code", "country", "country_code",
    "latitude", "longitude", "opening_hours", "category", "brand_wikidata_id",
    "source_url", "specstream_list_url",
]
FILE = "retail_store_locations_sample_2026.parquet"
SOURCES = {
    "local": Path(__file__).resolve().parent.parent / "data" / FILE,
    "huggingface": f"https://huggingface.co/datasets/SpecStreamAI/us-global-retail-store-locations-2026/resolve/main/data/{FILE}",
    "zenodo": f"https://zenodo.org/records/24821445/files/{FILE}?download=1",
}


def load(source: str = "local") -> pd.DataFrame:
    """Return the 5,000 rows as a DataFrame. source is "local", "huggingface" or "zenodo"."""
    where = SOURCES[source]
    if source != "local":
        import io
        import urllib.request

        with urllib.request.urlopen(where, timeout=60) as resp:
            return pd.read_parquet(io.BytesIO(resp.read()))[COLUMNS]
    return pd.read_parquet(where)[COLUMNS]
