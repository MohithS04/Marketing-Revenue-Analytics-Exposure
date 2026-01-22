#!/bin/bash

echo "🚀 Starting Marketing Analytics Pipeline..."

# 1. Generate Fresh Data
echo "Step 1: Generating Data..."
python3 src/generate_data.py

# 2. Setup/Reset Database
echo "Step 2: Setting up Database..."
python3 src/setup_db.py

# 3. Run Python Analysis Scripts
echo "Step 3: Running Trend Analysis..."
python3 notebooks/trend_analysis.py

echo "Step 4: Preparing Dashboard Data..."
python3 src/prepare_dashboard_data.py

echo "Step 5: Generating Interactive Charts..."
python3 src/create_interactive_charts.py

echo "✅ Pipeline Complete!"
echo "------------------------------------------------"
echo "outputs available in: output/"
echo "database available in: db/analytics.db"
echo "------------------------------------------------"
