## Requirements

- Python 3.8+
- `requests`
- `beautifulsoup4`
- `pandas`
- `numpy`

Install dependencies:
```bash
pip install requests beautifulsoup4 pandas numpy
```

Usage
Run the pipeline:

```bash
python etl_pipeline.py
```

This will:
1. Fetch GDP data from the archived Wikipedia page
2. Convert GDP figures to USD billions
3. Save results to `Countries_by_GDP.csv`
4. Load results into `World_Economies.db` (table: `Countries_by_GDP`)
5. Run a sample query returning all countries with GDP ≥ $100 billion
6. Write progress logs to `etl_log.txt`

Configuration
| Variable | Description | Default |
|---|---|---|
| `url` | Source URL for GDP data | Wikipedia via Wayback Machine |
| `db_name` | SQLite database filename | `World_Economies.db` |
| `table_name` | Database table name | `Countries_by_GDP` |
| `csv_path` | Output CSV file path | `./Countries_by_GDP.csv` |

## Sample Output
