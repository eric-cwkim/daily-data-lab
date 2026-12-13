-- WHERE filters orders; HAVING filters the resulting category groups.
SELECT
    category,
    COUNT(*) AS paid_order_count,
    SUM(amount_cents) AS total_cents
FROM orders
WHERE status = 'paid'
GROUP BY category
HAVING COUNT(*) >= :min_orders
   AND SUM(amount_cents) >= :min_total_cents
ORDER BY total_cents DESC, category ASC;
