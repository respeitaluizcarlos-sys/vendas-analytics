SELECT
    p.product_category_name AS categoria,
    COUNT(*) AS itens_vendidos,
    ROUND(SUM(i.price), 2) AS faturamento
FROM order_items i
JOIN products p ON p.product_id = i.product_id
JOIN orders o ON o.order_id = i.order_id
WHERE o.order_status = 'delivered'
GROUP BY categoria
ORDER BY faturamento DESC
LIMIT 10;