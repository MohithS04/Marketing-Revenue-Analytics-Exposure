-- Marketing & Revenue Analytics - SQL Analysis
-- Database: sqlite

-- 1. Daily Revenue and Traffic Trend
-- Aggregates sessions, orders, and revenue by day.
SELECT 
    DATE(t.session_start_time) as date,
    COUNT(DISTINCT t.session_id) as sessions,
    COUNT(DISTINCT tr.transaction_id) as orders,
    SUM(tr.revenue) as total_revenue,
    (COUNT(DISTINCT tr.transaction_id) * 1.0 / COUNT(DISTINCT t.session_id)) * 100 as conversion_rate
FROM web_traffic t
LEFT JOIN transactions tr ON t.session_id = tr.session_id
GROUP BY 1
ORDER BY 1;

-- 2. Marketing Channel Performance
-- Analyzes traffic quality and revenue contribution by channel.
SELECT 
    t.channel,
    COUNT(DISTINCT t.session_id) as sessions,
    COUNT(DISTINCT tr.transaction_id) as orders,
    SUM(tr.revenue) as revenue,
    AVG(tr.revenue) as aov
FROM web_traffic t
LEFT JOIN transactions tr ON t.session_id = tr.session_id
GROUP BY 1
ORDER BY revenue DESC;

-- 3. Campaign ROI (Return on Ad Spend)
-- Joins marketing spend with attributed revenue.
-- Note: Simplified attribution (Last Click is inherent in the session data logic).
WITH campaign_revenue AS (
    SELECT 
        campaign,
        SUM(revenue) as revenue
    FROM web_traffic t
    JOIN transactions tr ON t.session_id = tr.session_id
    GROUP BY 1
)
SELECT 
    ms.campaign,
    ms.channel,
    SUM(ms.spend) as total_spend,
    SUM(ms.clicks) as clicks,
    COALESCE(cr.revenue, 0) as total_revenue,
    (COALESCE(cr.revenue, 0) - SUM(ms.spend)) as profit,
    (COALESCE(cr.revenue, 0) / NULLIF(SUM(ms.spend), 0)) as roas
FROM marketing_spend ms
LEFT JOIN campaign_revenue cr ON ms.campaign = cr.campaign
GROUP BY 1, 2
ORDER BY roas DESC;

-- 4. Session to Order Funnel by Device
SELECT 
    device,
    COUNT(session_id) as total_sessions,
    SUM(CASE WHEN has_transaction = 1 THEN 1 ELSE 0 END) as conversions,
    (SUM(CASE WHEN has_transaction = 1 THEN 1 ELSE 0 END) * 1.0 / COUNT(session_id)) * 100 as conv_rate
FROM web_traffic
GROUP BY 1;
