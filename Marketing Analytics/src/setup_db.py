
import pandas as pd
import sqlite3
import os

DB_PATH = 'db/analytics.db'
DATA_DIR = 'data'

def setup_database():
    # Connect to SQLite
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Load CSVs
    print("Loading data into SQLite...")
    
    marketing_df = pd.read_csv(f'{DATA_DIR}/marketing_spend.csv')
    marketing_df.to_sql('marketing_spend', conn, if_exists='replace', index=False)
    print(f"Loaded marketing_spend ({len(marketing_df)} rows)")
    
    traffic_df = pd.read_csv(f'{DATA_DIR}/web_traffic.csv')
    traffic_df.to_sql('web_traffic', conn, if_exists='replace', index=False)
    print(f"Loaded web_traffic ({len(traffic_df)} rows)")
    
    transactions_df = pd.read_csv(f'{DATA_DIR}/transactions.csv')
    transactions_df.to_sql('transactions', conn, if_exists='replace', index=False)
    print(f"Loaded transactions ({len(transactions_df)} rows)")
    
    # Create Indexes for performance
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_traffic_session ON web_traffic(session_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_traffic_date ON web_traffic(session_start_time)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_trans_session ON transactions(session_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_spend_date ON marketing_spend(date)")
    
    conn.commit()
    conn.close()
    print("Database setup complete.")

if __name__ == "__main__":
    setup_database()
