SELECT
    CASE
        WHEN date(o.order_delivered_customer_date) > date(o.order_estimated_delivery_date)
        THEN 'atrasado'
        ELSE 'no prazo'
    END AS entrega,
    COUNT(*) AS avaliacoes,
    ROUND(AVG(r.review_score), 2) AS nota_media
FROM orders o
JOIN order_reviews r ON r.order_id = o.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY entrega;