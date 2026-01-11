# Global Banking ETL Pipeline

## Overview
A robust ETL (Extract, Transform, Load) pipeline engineered in Python. It scrapes real-time market capitalization data for the world's top banks, normalizes the currency using vectorized Pandas operations, and loads the processed data into both a local SQL database and CSV format for downstream analysis.

## Tech Stack
* **Core:** Python 3.12+
* **Data Processing:** Pandas, NumPy (Vectorized operations for performance)
* **Extraction:** BeautifulSoup4, Requests
* **Storage:** SQLite3

## Key Features
* **Resilient Extraction:** targeted scraping logic to handle HTML structure variations.
* **Optimized Transformation:** Replaced loop-based calculations with NumPy vectorization for faster runtime.
* **Audit Logging:** Full-stage timestamp logging for process tracking and debugging.

## How to Run
1.  Install dependencies: `pip install -r requirements.txt`
2.  Run the pipeline: `python banks_project.py`