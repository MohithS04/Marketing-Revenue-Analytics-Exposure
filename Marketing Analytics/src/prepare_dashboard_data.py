
import pandas as pd
import os

DATA_DIR = 'data'
OUTPUT_DIR = 'output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def prepare_dashboard_data():
    print("Reading raw data...")
    spend = pd.read_csv(f'{DATA_DIR}/marketing_spend.csv')
    traffic = pd.read_csv(f'{DATA_DIR}/web_traffic.csv')
    transactions = pd.read_csv(f'{DATA_DIR}/transactions.csv')
    
    # Pre-process dates
    spend['date'] = pd.to_datetime(spend['date'])
    traffic['date'] = pd.to_datetime(traffic['session_start_time']).dt.date
    traffic['date'] = pd.to_datetime(traffic['date'])
    
    # Aggregate Traffic & Sales
    # We aggregate by Date, Channel, Campaign, Device to keep granularity where possible
    # Note: Spend is not by Device, so we will have null Spend for rows with Device breakdown if we join strictly.
    # To make it friendly for a single flat table in Tableau/PBI, usually we accept duplication of spend or just aggregate everything to the lowest common denominator (Date, Channel, Campaign).
    # Let's do two files: 
    # 1. Main Performance (Date, Channel, Campaign) - includes Spend, Clicks, Sessions, Revenue
    # 2. Audience/Device (Date, Channel, Device) - includes Sessions, Revenue
    
    # --- 1. Channel Performance (Date, Channel, Campaign) ---
    traffic_agg = traffic.groupby(['date', 'channel', 'campaign']).agg(
        sessions=('session_id', 'count')
    ).reset_index()
    
    # Join Transactions to Traffic first to get revenue per session attributes
    # But easier: Aggregate transactions by Date, Channel, Campaign (via session join)
    trans_merged = transactions.merge(traffic[['session_id', 'date', 'channel', 'campaign']], on='session_id', how='left')
    revenue_agg = trans_merged.groupby(['date', 'channel', 'campaign']).agg(
        transactions=('transaction_id', 'count'),
        revenue=('revenue', 'sum')
    ).reset_index()
    
    # Merge Traffic + Revenue
    perf = traffic_agg.merge(revenue_agg, on=['date', 'channel', 'campaign'], how='outer')
    
    # Merge with Spend
    # keys: date, channel, campaign
    full_perf = perf.merge(spend, on=['date', 'channel', 'campaign'], how='outer')
    
    # Fill NAs
    full_perf.fillna(0, inplace=True)
    
    # Calculate derived metrics for convenience
    full_perf['cpa'] = full_perf['spend'] / full_perf['transactions']
    full_perf['roas'] = full_perf['revenue'] / full_perf['spend']
    
    output_path = f'{OUTPUT_DIR}/dashboard_channel_performance.csv'
    full_perf.to_csv(output_path, index=False)
    print(f"Created {output_path}")

    # --- 2. Daily Device Trends (Date, Device) ---
    device_agg = traffic.groupby(['date', 'device']).agg(
        sessions=('session_id', 'count')
    ).reset_index()
    
    # Revenue by Device
    trans_device = transactions.merge(traffic[['session_id', 'device']], on='session_id', how='left')
    trans_device['date'] = pd.to_datetime(trans_device['transaction_time']).dt.date
    trans_device['date'] = pd.to_datetime(trans_device['date'])
    
    rev_device = trans_device.groupby(['date', 'device']).agg(
        transactions=('transaction_id', 'count'),
        revenue=('revenue', 'sum')
    ).reset_index()
    
    device_perf = device_agg.merge(rev_device, on=['date', 'device'], how='outer').fillna(0)
    
    output_path_2 = f'{OUTPUT_DIR}/dashboard_device_trends.csv'
    device_perf.to_csv(output_path_2, index=False)
    print(f"Created {output_path_2}")

if __name__ == "__main__":
    prepare_dashboard_data()
