import requests
import pandas as pd
from io import StringIO

URL = "https://en.wikipedia.org/wiki/Maximum_break#List_of_official_maximum_breaks"

headers = {"User-Agent": "Mozilla/5.0"}

resp = requests.get(URL, headers=headers, timeout=30)
resp.raise_for_status()

html = resp.text

# IMPORTANT: wrap HTML string so pandas doesn't treat it like a filename
tables = pd.read_html(StringIO(html))

print(f"Found {len(tables)} tables")

# Pick the one that has Opponent column
target = None
for i, t in enumerate(tables):
    cols = [str(c).strip() for c in t.columns]
    if "Opponent" in cols and "Event" in cols:
        print("Using table index:", i)
        print("Columns:", cols)
        target = t
        break

if target is None:
    raise RuntimeError("Couldn't find the table with Opponent + Event columns.")

target.columns = [str(c).strip() for c in target.columns]
target.to_csv("maximum_breaks_official.csv", index=False)

print("Saved: maximum_breaks_official.csv")
print(target.head(5))
