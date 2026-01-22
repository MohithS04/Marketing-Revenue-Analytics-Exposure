# Project Title: End-to-End Marketing & Revenue Analytics Suite

## 🚀 Short Description (for Repo "About")
A full-stack data analytics portfolio project simulating a $180k/quarter e-commerce business. Features synthetic data generation, SQL warehousing, A/B test statistical analysis, and interactive Plotly dashboards.

---

## 📝 Project Overview
This project demonstrates a complete lifecycle of a data analytics workflow, designed to emulate the day-to-day responsibilities of a Marketing Analyst or Data Scientist. 

Unlike standard "Titanic" or "Iris" datasets, this project **generates its own realistic business data**—simulating 80,000+ web sessions, multi-channel marketing spend (Google/Meta), and transaction logs—to solve ambiguous business problems.

### 🛠 Tech Stack
-   **Python**: Data Simulation (`Faker`, `NumPy`), Statistical Analysis (`SciPy`), Interactive Viz (`Plotly`).
-   **SQL (SQLite)**: Data Warehousing, Funnel Queries, Ranking Logic.
-   **Business Intelligence**: Automated Dashboarding concepts (Interactive HTML reports).
-   **Excel**: Pivot Table analysis and VLOOKUP reconciliation guides.

## 🔑 Key Features
1.  **Synthetic Data Engine**: Custom Python script that generates realistic marketing funnels, including seasonality, random noise, and channel-specific conversion rates.
2.  **A/B Testing Framework**: Rigorous statistical evaluation (Chi-Square) of a landing page experiment, identifying a **16% lift** in conversion rate with 95% confidence.
3.  **Modern Dashboarding**: Interactive, zoomable HTML dashboard tracking Daily Revenue, Campaign Efficiency (ROAS), and Drop-off Funnels.
4.  **SQL ETL**: Raw logs $\to$ Structured Tables $\to$ Actionable Insights.

## 📊 Sample Insights
-   **Campaign Efficiency**: The "Promo Spring" Paid Social campaign delivered a **5.1x ROAS**, significantly outperforming broad "Competitor" Search campaigns (1.3x ROAS).
-   **Device Friction**: Mobile traffic accounts for 60% of visits but only 45% of revenue, highlighting a critical UX optimization opportunity.
-   **Experimentation**: The new landing page variant (`V2`) demonstrated a statistically significant improvement, validated by a p-value < 0.05.

## 💻 How to Run
Cloning this repo gives you the full environment.

1.  **Initialize Environment**:
    ```bash
    pip install pandas numpy faker plotly scipy matplotlib
    ```
2.  **Run the Pipeline** (Generates fresh data & reports):
    ```bash
    ./run_pipeline.sh
    ```
    *Or run manually:*
    ```bash
    python src/generate_data.py           # Gen Data
    python src/setup_db.py                # ETL to SQL
    python notebooks/trend_analysis.py    # Time Series
    python src/create_interactive_charts.py # Dashboards
    ```
3.  **Explore**:
    -   Open `output/interactive_dashboard.html` in your browser.
    -   Check `executive_insights.md` for the business report.
