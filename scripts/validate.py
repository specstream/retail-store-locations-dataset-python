"""Check the sample: python scripts/validate.py [local|huggingface|zenodo]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from retail_locations import load, validate  # noqa: E402

df = load(sys.argv[1] if len(sys.argv) > 1 else "local")
problems = validate(df)
print(f"{len(df)} rows, {df.brand.nunique()} brands, {df.country.nunique()} countries")
for p in problems:
    print("FAIL", p)
print("OK" if not problems else f"{len(problems)} problems")
sys.exit(1 if problems else 0)
