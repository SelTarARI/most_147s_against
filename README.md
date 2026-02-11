# Most 147s Conceded in Professional Snooker

This repository answers a stat that isn’t typically published in snooker results databases:

> **Which player has had the most official maximum breaks (147s) scored against them?**

The approach is intentionally simple and reproducible:

1. extract the official maximum-break table (including **Opponent**) from Wikipedia,
2. load it into SQLite,
3. run a SQL aggregation.

---

## Data source

Wikipedia — *Maximum break → List of official maximum breaks*:

* [https://en.wikipedia.org/wiki/Maximum_break#List_of_official_maximum_breaks](https://en.wikipedia.org/wiki/Maximum_break#List_of_official_maximum_breaks)

This page is used because the table includes an **Opponent** for each official maximum break.

---

## What’s in this repo

```text
.
├── table_extraction.py       # Downloads + extracts the Wikipedia table to CSV
├── load_to_sqlite.py         # Loads the CSV into a local SQLite database
├── query.py                  # Runs the SQL query and prints the top results
├── maximum_breaks_official.csv   # (generated) extracted table
└── snooker_147s.db               # (generated) SQLite database
```

---

## Requirements

* Python 3.9+
* pandas
* requests
* lxml and/or html5lib (HTML table parsing)

Install:

```bash
pip install pandas requests lxml html5lib
```

---

## Step 1 — Extract the table

Run:

```bash
python table_extraction.py
```

Creates:

* `maximum_breaks_official.csv`

The script also prints:

* how many tables were found on the page
* which table index was selected
* the first few extracted rows (sanity check)

---

## Step 2 — Load into SQLite

Run:

```bash
python load_to_sqlite.py
```

Creates:

* `snooker_147s.db`

Table name:

* `maximum_breaks`

---

## Step 3 — Run the SQL query

Run:

```bash
python query.py
```

This executes:

```sql
SELECT
    Opponent AS opponent_name,
    COUNT(*) AS conceded_147s
FROM maximum_breaks
GROUP BY Opponent
ORDER BY conceded_147s DESC;
```

By default, `query.py` prints the top 20 rows.

---

## Notes

* “Conceded a 147” is not necessarily a defensive failure; it can correlate with long careers, frequent matches against elite break-builders, and long-format events.
* This repo counts **official maximum breaks** as listed in the Wikipedia section above.
* Wikipedia page structure can change; if the extractor ever fails, the error message will indicate it couldn’t find a table with `Opponent` and `Event` columns.

---

## License

MIT License

This license applies to the **code in this repository**, not to Wikipedia content or any underlying snooker data.
