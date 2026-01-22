# Marketing & Revenue Analytics Project

## Overview
This project simulates a realistic marketing and revenue analytics environment for a fictional e-commerce brand, "ShopNow". The goal is to demonstrate end-to-end data skills including data generation, SQL querying, A/B measurement, and dashboard preparation.

## Project Structure
- `data/`: Generated CSV datasets (Marketing Spend, Traffic, Transactions).
- `db/`: SQLite database file (`analytics.db`).
- `notebooks/`: Jupyter notebooks for A/B testing and analysis.
- `sql/`: SQL scripts for analysis and insights.
- `src/`: Python source code for data generation and database setup.
- `output/`: Final reports and dashboard data.

## Getting Started
1. **Generate Data**: Run `python src/generate_data.py` to create fresh synthetic data.
2. **Setup Database**: Run `python src/setup_db.py` to load data into SQLite.
3. **Analyze**: Explore `notebooks/ab_testing_analysis.ipynb` or run SQL queries in `sql/analysis.sql`.

## Key Metrics
- **Performance**: Revenue, Conversion Rate, AOV.
- **Marketing**: CPA, ROAS, Session Trends.
- **Experimentation**: Lift, Significance, Confidence Intervals.
