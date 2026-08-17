-- Monthly revenue
SELECT DATE_TRUNC('month', order_date) month, ROUND(SUM(net_revenue),2) revenue
FROM orders GROUP BY 1 ORDER BY 1;

-- Regional revenue
SELECT c.region, ROUND(SUM(o.net_revenue),2) revenue, COUNT(DISTINCT o.customer_id) customers
FROM orders o JOIN customers c USING(customer_id)
GROUP BY c.region ORDER BY revenue DESC;

-- Category performance
SELECT p.category, ROUND(SUM(o.net_revenue),2) revenue, SUM(o.quantity) units_sold
FROM orders o JOIN products p USING(product_id)
GROUP BY p.category ORDER BY revenue DESC;

-- Customer value
SELECT customer_id, COUNT(DISTINCT order_id) orders,
ROUND(SUM(net_revenue),2) revenue, ROUND(AVG(net_revenue),2) avg_order_value
FROM orders GROUP BY customer_id ORDER BY revenue DESC;

-- Repeat customer rate
WITH x AS (SELECT customer_id,COUNT(DISTINCT order_id) order_count FROM orders GROUP BY customer_id)
SELECT ROUND(100.0*AVG(CASE WHEN order_count>1 THEN 1.0 ELSE 0.0 END),2) repeat_customer_rate_pct FROM x;
