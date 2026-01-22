
# Excel Analysis Guide: Marketing Performance

## Objective
Simulate a typical analyst task: "Here is the raw data, tell me which channel is performing best."

## Files to Use
-   `data/web_traffic.csv`
-   `data/transactions.csv`
-   `data/marketing_spend.csv`

## Part 1: Data Preparation (VLOOKUP / XLOOKUP)
1.  Open `web_traffic.csv`.
2.  We need to bring Revenue into this sheet.
3.  **Task**: Use `VLOOKUP` or `XLOOKUP` to match `session_id` from `web_traffic` table to `transactions` table.
    -   *Formula*: `=XLOOKUP(A2, transactions.csv!B:B, transactions.csv!E:E, 0)` (assuming E is Revenue).
    -   Fill down.

## Part 2: Pivot Tables
1.  **Channel Performance**:
    -   Insert > Pivot Table.
    -   Rows: `Channel`.
    -   Values: Count of `session_id` (Traffic), Sum of `Revenue`, Average of `Revenue` (AOV).
    -   *Calculated Field*: `Conversion Rate` = `Count of Transactions` / `Count of Sessions`.

2.  **Daily Trend**:
    -   Rows: `session_start_time` (Group by Days).
    -   Values: Sum of `Revenue`.
    -   *Chart*: Insert Line Chart to visualize the trend.

3.  **Campaign ROI** (Advanced):
    -   This requires joining `marketing_spend` data.
    -   Since the granularity differs (Day/Channel/Campaign vs Session), aggregate Traffic/Revenue first, then merge with Spend in a new sheet or using Power Pivot (Data Model).

## Part 3: A/B Testing (Data Analysis Toolpak)
1.  Open `data/ab_test_results.csv`.
2.  Create a Pivot Table: Rows = `group`, Values = `converted` (Average). This gives the Conversion Rate.
3.  Use `Data > Data Analysis > t-Test: Two-Sample Assuming Unequal Variances` to test significance statistically.
