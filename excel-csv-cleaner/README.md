# Excel / CSV Cleaner

Cleans a messy spreadsheet export: trims stray spaces, normalizes column headers, removes empty rows and exact duplicates.

```bash
python3 clean_csv.py sample-messy.csv sample-cleaned.csv
# Rows: 6 -> 3 (removed 3 empty/duplicate rows)
```

`sample-messy.csv` is fictional demo data; `sample-cleaned.csv` is the verified output of running the script on it.
