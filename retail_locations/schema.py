"""Schema and privacy checks for the sample. Returns a list of problems; an empty list means the file passes."""
import re

import pandas as pd

from .loader import COLUMNS

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?:\+\d[\d\s().-]{7,}\d)|(?:\(?\b\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}\b)")
REQUIRED = ["brand", "city", "country", "country_code"]


def validate(df: pd.DataFrame, expected_rows: int | None = 5000) -> list[str]:
    problems = []
    if list(df.columns) != COLUMNS:
        problems.append(f"columns differ: {list(df.columns)}")
    if expected_rows is not None and len(df) != expected_rows:
        problems.append(f"expected {expected_rows} rows, found {len(df)}")
    for col in REQUIRED:
        empty = int((df[col].fillna("").astype(str).str.strip() == "").sum())
        if empty:
            problems.append(f"{empty} rows with empty {col}")
    if any("phone" in c.lower() for c in df.columns):
        problems.append("a phone column is present")
    text = df.drop(columns=["source_url", "specstream_list_url"]).fillna("").astype(str)
    emails = int(text.apply(lambda c: c.str.contains(EMAIL)).sum().sum())
    phones = int(text.apply(lambda c: c.str.contains(PHONE)).sum().sum())
    if emails:
        problems.append(f"{emails} cells hold an email address")
    if phones:
        problems.append(f"{phones} cells hold a phone number")
    lat = df.latitude.dropna()
    lon = df.longitude.dropna()
    if not lat.between(-90, 90).all() or not lon.between(-180, 180).all():
        problems.append("coordinates out of range")
    if not df.country_code.str.fullmatch(r"[A-Z]{2}").all():
        problems.append("country_code is not ISO alpha 2")
    return problems
