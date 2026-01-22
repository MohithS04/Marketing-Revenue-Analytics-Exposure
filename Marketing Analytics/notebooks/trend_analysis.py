
import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_DIR = 'data'
OUTPUT_DIR = 'output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def analyze_trends():
    print("Loading data for trend analysis...")
    transactions = pd.read_csv(f'{DATA_DIR}/transactions.csv')
    
    # Convert dates
    transactions['transaction_time'] = pd.to_datetime(transactions['transaction_time'])
    transactions['date'] = transactions['transaction_time'].dt.date
    
    # Daily Aggregation
    daily_revenue = transactions.groupby('date')['revenue'].sum().reset_index()
    daily_revenue['date'] = pd.to_datetime(daily_revenue['date'])
    daily_revenue = daily_revenue.set_index('date')
    
    # Calculate Moving Averages
    daily_revenue['MA_7'] = daily_revenue['revenue'].rolling(window=7).mean()
    daily_revenue['MA_30'] = daily_revenue['revenue'].rolling(window=30).mean()
    
    # Save to CSV
    output_path = f'{OUTPUT_DIR}/revenue_trends.csv'
    daily_revenue.to_csv(output_path)
    print(f"Saved trend data to {output_path}")
    
    # Simple Plot (if matplotlib works in this environment context)
    try:
        plt.figure(figsize=(12, 6))
        plt.plot(daily_revenue.index, daily_revenue['revenue'], label='Daily Revenue', alpha=0.5)
        plt.plot(daily_revenue.index, daily_revenue['MA_7'], label='7-Day MA', color='orange', linewidth=2)
        plt.title('Daily Revenue Trend with 7-Day Moving Average')
        plt.xlabel('Date')
        plt.ylabel('Revenue ($)')
        plt.legend()
        plt.grid(True)
        plt.savefig(f'{OUTPUT_DIR}/revenue_trend_plot.png')
        print(f"Saved plot to {OUTPUT_DIR}/revenue_trend_plot.png")
    except Exception as e:
        print(f"Could not save plot: {e}")

if __name__ == "__main__":
    analyze_trends()
