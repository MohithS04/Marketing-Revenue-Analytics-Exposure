
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

DATA_DIR = 'data'
OUTPUT_DIR = 'output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_interactive_dashboard():
    print("Generating interactive charts...")
    
    # Load Data
    spend = pd.read_csv(f'{DATA_DIR}/marketing_spend.csv')
    traffic = pd.read_csv(f'{DATA_DIR}/web_traffic.csv')
    transactions = pd.read_csv(f'{DATA_DIR}/transactions.csv')
    
    # Pre-processing
    transactions['date'] = pd.to_datetime(transactions['transaction_time']).dt.date
    daily_revenue = transactions.groupby('date')['revenue'].sum().reset_index()
    
    # Campaign Performance Data
    # Merge Spend with Revenue (approximate by campaign name)
    # Note: Precise join requires date linkage too, but for campaign summary we can group by campaign
    campaign_spend = spend.groupby(['channel', 'campaign']).agg(
        total_spend=('spend', 'sum'),
        total_clicks=('clicks', 'sum'),
        total_impressions=('impressions', 'sum')
    ).reset_index()
    
    # Get revenue by campaign (via traffic attribution)
    trans_w_campaign = transactions.merge(traffic[['session_id', 'campaign']], on='session_id', how='left')
    campaign_rev = trans_w_campaign.groupby('campaign')['revenue'].sum().reset_index()
    
    campaign_perf = campaign_spend.merge(campaign_rev, on='campaign', how='left').fillna(0)
    campaign_perf['roas'] = campaign_perf['revenue'] / campaign_perf['total_spend']
    campaign_perf['cpa'] = campaign_perf['total_spend'] / (campaign_perf['revenue'] / 50) # Approx conversions from revenue/50 AOV
    
    # --- Chart 1: Interactive Trend with Dropdown (Revenue/Sessions/Orders) ---
    # We need to aggregate daily sessions and orders too
    daily_stats = transactions.groupby('date').agg(
        revenue=('revenue', 'sum'),
        orders=('transaction_id', 'count')
    ).reset_index()
    
    # Merge sessions
    daily_sessions = traffic.groupby(pd.to_datetime(traffic['session_start_time']).dt.date)['session_id'].count().reset_index()
    daily_sessions.columns = ['date', 'sessions']
    daily_stats = daily_stats.merge(daily_sessions, on='date', how='outer').fillna(0)
    
    fig_trend = go.Figure()
    
    # Add Traces
    fig_trend.add_trace(go.Scatter(x=daily_stats['date'], y=daily_stats['revenue'], name='Revenue', mode='lines', visible=True))
    fig_trend.add_trace(go.Scatter(x=daily_stats['date'], y=daily_stats['sessions'], name='Sessions', mode='lines', visible=False))
    fig_trend.add_trace(go.Scatter(x=daily_stats['date'], y=daily_stats['orders'], name='Orders', mode='lines', visible=False))
    
    # Add Dropdown
    fig_trend.update_layout(
        title="Daily Performance Trend (Select Metric)",
        xaxis_title="Date",
        updatemenus=[
            dict(
                active=0,
                buttons=list([
                    dict(label="Revenue",
                         method="update",
                         args=[{"visible": [True, False, False]},
                               {"yaxis": {"title": "Revenue ($)"}}]),
                    dict(label="Sessions",
                         method="update",
                         args=[{"visible": [False, True, False]},
                               {"yaxis": {"title": "Sessions"}}]),
                    dict(label="Orders",
                         method="update",
                         args=[{"visible": [False, False, True]},
                               {"yaxis": {"title": "Orders"}}]),
                ]),
                direction="down",
                x=0.05,
                xanchor="left",
                y=1.15,
                yanchor="top"
            ),
        ]
    )
    fig_trend.update_xaxes(rangeslider_visible=True)
    
    # --- Chart 2: Campaign Efficiency (Scatter) ---
    fig_scatter = px.scatter(campaign_perf, 
                             x='total_spend', 
                             y='revenue', 
                             size='total_clicks', 
                             color='channel',
                             hover_name='campaign',
                             title='Campaign Efficiency: Spend vs Revenue (Size = Clicks)',
                             labels={'total_spend': 'Total Spend ($)', 'revenue': 'Total Revenue ($)'})
    
    # --- Chart 3: Channel ROAS (Bar) ---
    fig_bar = px.bar(campaign_perf, 
                     x='channel', 
                     y='roas', 
                     color='campaign', 
                     title='ROAS by Channel & Campaign',
                     labels={'roas': 'Return on Ad Spend'})

    # --- Chart 4: Conversion Funnel ---
    # Aggregate stages
    total_sessions = len(traffic)
    products_viewed = int(total_sessions * 0.45) # Simulated step
    add_to_cart = int(total_sessions * 0.12)     # Simulated step
    transactions_count = len(transactions)
    
    fig_funnel = go.Figure(go.Funnel(
        y = ["Sessions", "Product Views", "Add to Cart", "Transactions"],
        x = [total_sessions, products_viewed, add_to_cart, transactions_count],
        textinfo = "value+percent initial"
    ))
    fig_funnel.update_layout(title="Overall Conversion Funnel")
    
    # Create a single HTML file with all charts
    with open(f'{OUTPUT_DIR}/interactive_dashboard.html', 'w') as f:
        f.write("<html><head><title>Marketing Analytics Dashboard</title></head><body>")
        f.write("<h1 style='font-family: sans-serif; text-align: center;'>Marketing Performance Dashboard</h1>")
        
        f.write("<div style='width: 90%; margin: auto;'>")
        f.write("<h2>1. Temporal Trends</h2>")
        f.write(fig_trend.to_html(full_html=False, include_plotlyjs='cdn'))
        
        f.write("<h2>2. Conversion Funnel</h2>")
        f.write(fig_funnel.to_html(full_html=False, include_plotlyjs='cdn'))
        
        f.write("<h2>3. Campaign Efficiency</h2>")
        f.write(fig_scatter.to_html(full_html=False, include_plotlyjs='cdn'))
        
        f.write("<h2>4. Channel Performance</h2>")
        f.write(fig_bar.to_html(full_html=False, include_plotlyjs='cdn'))
        f.write("</div>")
        
        f.write("</body></html>")
        
    print(f"Interactive dashboard saved to {OUTPUT_DIR}/interactive_dashboard.html")

if __name__ == "__main__":
    create_interactive_dashboard()
