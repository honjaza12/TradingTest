Experimental repository focused on testing the integration between **Python** and relational **SQL databases (SQLite)** for financial time-series processing, trend modeling, and stock market prediction.

## Key Features
* **Market Data Ingestion:** Downloads historical equity and index data (OHLCV) via `yfinance` and stores normalized tables in a local SQLite database (`market.db`).
* **SQL Time-Series Processing:** Uses SQL queries (`WHERE`, `GROUP BY`, `strftime`, and Window Functions) to filter custom date ranges, aggregate monthly closing averages, and compute rolling indicators directly in the database layer.
* **Trend Modeling & Visualization:** Applies log-linear regression (`numpy`) to fit exponential growth trends and visualizes price action alongside model predictions using `matplotlib`.

## Tech Stack
* **Languages:** Python 3, SQL (SQLite)
* **Libraries:** `pandas`, `numpy`, `yfinance`, `matplotlib`, `sqlite3`
