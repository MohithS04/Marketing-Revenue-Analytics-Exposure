
# Dashboard Design Specification

## Overview
This document outlines the layout and logic for the **Marketing Performance Dashboard**. This dashboard should be built in Tableau or Power BI using the generated data sources.

## Data Sources
1.  **`output/dashboard_channel_performance.csv`**: Main source for KPIs, Channel, and Campaign analysis.
2.  **`output/dashboard_device_trends.csv`**: Source for Device and daily trend views.

## Dashboard Structure

### Tab 1: Executive Overview
**Goal**: High-level snapshot of business health.

**KPI Cards (Top Row)**
-   **Total Revenue**: Sum(Revenue)
-   **Total Spend**: Sum(Spend)
-   **ROAS**: Sum(Revenue) / Sum(Spend)
-   **Overall Conversion Rate**: Sum(Transactions) / Sum(Sessions)

**Charts**
1.  **Revenue vs. Spend Trend (Dual Axis Line/Bar)**
    -   **X-Axis**: Date (Day/Week)
    -   **Y-Axis 1 (Bar)**: Revenue
    -   **Y-Axis 2 await (Line)**: Spend
    -   *Insight*: Monitor profitability trends over time.

2.  **Channel Performance (Horizontal Bar Chart)**
    -   **Y-Axis**: Channel
    -   **X-Axis**: Revenue
    -   **Color**: ROAS (Red < 1.0, Green > 4.0)

### Tab 2: Marketing Deep Dive
**Goal**: Optimize campaign spend.

**Filters**: Date Range, Channel.

**Charts**
1.  **Scatter Plot: Cost vs. Return**
    -   **Detail**: Campaign Name
    -   **X-Axis**: Spend
    -   **Y-Axis**: Revenue
    -   **Size**: Clicks
    -   *Insight*: Identify outliers (High Spend/Low Revenue = "Bleeders", Low Spend/High Revenue = "Stars").

2.  **Funnel Metrics Table**
    -   **Columns**: Channel, Impressions, Clicks, CTR, Sessions, Conversions, Conv Rate, CPA.
    -   *Logic*:
        -   `CTR` = Clicks / Impressions
        -   `CPA` = Spend / Transactions

### Tab 3: Website & Experimentation
**Goal**: Understand user behavior.

**Charts**
1.  **Traffic Share by Device (Donut Chart)**
    -   Dimension: Device
    -   Measure: Sessions

2.  **Conversion Rate Trend by Device (Line Chart)**
    -   **X-Axis**: Date
    -   **Y-Axis**: Conversion Rate
    -   **Color**: Device
    -   *Insight*: Is Mobile converting worse than Desktop? (Expected: Yes)

## Power BI / Tableau Tips
-   **Calculated Fields**:
    -   Create `ROAS` manually if not pre-calculated correctly by agg mode. `Sum(Revenue) / Sum(Spend)`.
    -   Create `CPA`: `Sum(Spend) / Sum(Transactions)`.
-   **Formatting**: Use Green for Money/Revenue, Blue for Traffic/Users.
