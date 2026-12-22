# Global banking ETL

A small ETL script in Python. It scrapes the ten largest banks by market capitalization, converts the figures from US dollars to pounds, euros and rupees, and saves the result to a CSV file and a SQLite table.

## How it works

1. **Extract:** Requests and BeautifulSoup read the "By market capitalization" table from an [archived Wikipedia page](https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks) (September 2023). The snapshot never changes, so every run gives the same numbers.
2. **Transform:** pandas adds one column per currency, using the rates in `exchange_rate.csv`.
3. **Load:** the table goes to `Largest_banks_data.csv` and to `Largest_banks` in `Banks.db`.
4. **Query:** three SQL queries run against the new table and print their results.

Each stage writes a timestamped line to `code_log.txt`.

## Run it

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python bank_project.py
```

The rates in `exchange_rate.csv` are fixed values, not live ones. Edit the file to use your own.
