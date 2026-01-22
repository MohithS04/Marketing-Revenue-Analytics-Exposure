
import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import datetime, timedelta
import uuid
import os

# Initialize Faker
fake = Faker()
Faker.seed(42)
np.random.seed(42)
random.seed(42)

# Configuration
START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2025, 3, 31)
DAYS = (END_DATE - START_DATE).days + 1

# Traffic Settings
AVG_DAILY_SESSIONS = 1000
SEASONALITY_FACTOR = 0.2  # 20% fluctuation

# Marketing Channels & Performance Benchmarks (approximate)
CHANNELS = {
    'Organic Search': {'cpc': 0, 'ctr': 0.0, 'conv_rate': 0.035},
    'Direct': {'cpc': 0, 'ctr': 0.0, 'conv_rate': 0.040},
    'Paid Search': {'cpc': 1.50, 'ctr': 0.04, 'conv_rate': 0.030},
    'Paid Social': {'cpc': 0.80, 'ctr': 0.015, 'conv_rate': 0.025},
    'Email': {'cpc': 0, 'ctr': 0.0, 'conv_rate': 0.050},
    'Referral': {'cpc': 0, 'ctr': 0.0, 'conv_rate': 0.035}
}

CAMPAIGNS = {
    'Paid Search': ['Brand_Exact', 'Competitor', 'Generic_Keywords'],
    'Paid Social': ['Retargeting_Catalog', 'Prospecting_Lookalike', 'Promo_Spring'],
    'Email': ['Newsletter_Weekly', 'Abandoned_Cart', 'Welcome_Series'],
    'Organic Search': ['(organic)'],
    'Direct': ['(direct)'],
    'Referral': ['(referral)']
}

OUTPUT_DIR = 'data'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_marketing_spend(days=DAYS):
    data = []
    
    for day in range(days):
        current_date = START_DATE + timedelta(days=day)
        
        # Simple seasonality: Weekends are busier? Or maybe weekdays. Let's add random noise.
        daily_fluctuation = 1 + np.random.normal(0, 0.1)
        
        for channel, stats in CHANNELS.items():
            if stats['cpc'] > 0: # Paid channels
                for campaign in CAMPAIGNS[channel]:
                    # Base impressions
                    base_imps = np.random.randint(1000, 10000)
                    if channel == 'Paid Search': base_imps = np.random.randint(500, 3000)
                    
                    impressions = int(base_imps * daily_fluctuation)
                    clicks = int(impressions * stats['ctr'] * np.random.normal(1, 0.05))
                    spend = round(clicks * stats['cpc'] * np.random.normal(1, 0.1), 2)
                    
                    data.append({
                        'date': current_date.date(),
                        'channel': channel,
                        'campaign': campaign,
                        'impressions': impressions,
                        'clicks': clicks,
                        'spend': spend
                    })
    
    df = pd.DataFrame(data)
    df.to_csv(f'{OUTPUT_DIR}/marketing_spend.csv', index=False)
    print(f"Generated marketing_spend.csv with {len(df)} rows.")
    return df

def generate_web_traffic_and_transactions(days=DAYS):
    sessions = []
    transactions = []
    
    for day in range(days):
        current_date = START_DATE + timedelta(days=day)
        daily_fluctuation = 1 + np.random.normal(0, SEASONALITY_FACTOR)
        day_sessions = int(AVG_DAILY_SESSIONS * daily_fluctuation)
        
        for _ in range(day_sessions):
            # Select Channel based on weighted probability
            channel_probs = [0.3, 0.2, 0.2, 0.2, 0.05, 0.05] # Org, Direct, Paid Search, Paid Social, Email, Ref
            channel = np.random.choice(list(CHANNELS.keys()), p=channel_probs)
            campaign = np.random.choice(CAMPAIGNS[channel])
            
            session_id = str(uuid.uuid4())
            user_id = str(uuid.uuid4()) # Simplifying: 1 session = 1 new user for now, recursive users is harder
            
            # Device
            device = np.random.choice(['Mobile', 'Desktop', 'Tablet'], p=[0.6, 0.35, 0.05])
            
            # Conversion Logic
            base_cr = CHANNELS[channel]['conv_rate']
            # Desktop converts better
            if device == 'Desktop': base_cr *= 1.2
            
            is_converted = np.random.random() < base_cr
            
            sessions.append({
                'session_id': session_id,
                'user_id': user_id,
                'session_start_time': current_date + timedelta(seconds=np.random.randint(0, 86400)),
                'channel': channel,
                'campaign': campaign,
                'device': device,
                'landing_page': np.random.choice(['/', '/shop', '/product/xyz', '/blog/post-1'], p=[0.4, 0.3, 0.2, 0.1]),
                'location': fake.country_code(),
                'has_transaction': is_converted
            })
            
            if is_converted:
                revenue = round(np.random.lognormal(4, 0.5), 2) # AOV approx $50-60
                if revenue < 10: revenue = 10.00
                
                transactions.append({
                    'transaction_id': str(uuid.uuid4()),
                    'session_id': session_id,
                    'user_id': user_id,
                    'transaction_time': current_date + timedelta(seconds=np.random.randint(0, 86400)), # Simplified
                    'revenue': revenue,
                    'items_count': np.random.randint(1, 5)
                })

    df_sessions = pd.DataFrame(sessions)
    df_transactions = pd.DataFrame(transactions)
    
    df_sessions.to_csv(f'{OUTPUT_DIR}/web_traffic.csv', index=False)
    df_transactions.to_csv(f'{OUTPUT_DIR}/transactions.csv', index=False)
    
    print(f"Generated web_traffic.csv with {len(df_sessions)} rows.")
    print(f"Generated transactions.csv with {len(df_transactions)} rows.")
    
    return df_sessions

def generate_ab_test_data():
    # Simulate an experiment on the "Spring Landing Page"
    # Control: Original /promo-spring
    # Variant: New Layout /promo-spring-v2
    
    # We will generate a separate small dataset purely for the AB test analysis task
    # It might overlap with main traffic or be a subset. Let's make it a subset of traffic logic but stored separately for clarity.
    
    n_samples = 5000
    data = []
    
    for _ in range(n_samples):
        group = np.random.choice(['Control', 'Variant'])
        
        # True conversion rates
        # Control: 3.0%
        # Variant: 3.5% (Lift!)
        
        cr = 0.030 if group == 'Control' else 0.035
        converted = 1 if np.random.random() < cr else 0
        
        data.append({
            'user_id': str(uuid.uuid4()),
            'group': group,
            'landing_page': '/promo-spring',
            'device': np.random.choice(['Mobile', 'Desktop']),
            'converted': converted
        })
        
    df = pd.DataFrame(data)
    df.to_csv(f'{OUTPUT_DIR}/ab_test_results.csv', index=False)
    print(f"Generated ab_test_results.csv with {len(df)} rows.")

if __name__ == "__main__":
    print("Starting data generation...")
    generate_marketing_spend()
    generate_web_traffic_and_transactions()
    generate_ab_test_data()
    print("Data generation complete.")
