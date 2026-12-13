-- Query 1: Total Orders

SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM staging.stg_orders;

-- Query 2: Total Customers
SELECT
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM staging.stg_customers;

-- Query 3: Total Merchandise Value

SELECT
    ROUND(SUM(price)::numeric, 2) AS merchandise_value
FROM staging.stg_order_items;

-- Query 4: Monthly Sales Analysis

SELECT
    DATE_TRUNC(
        'month',
        o.order_purchase_timestamp
    )::date AS sales_month,

    ROUND(SUM(oi.price)::numeric, 2) AS monthly_sales,

    COUNT(DISTINCT o.order_id) AS total_orders

FROM staging.stg_orders o

JOIN staging.stg_order_items oi
    ON o.order_id = oi.order_id

WHERE o.order_status = 'delivered'

GROUP BY 1

ORDER BY 1;

-- Query 5: Top 10 Product Categories

SELECT
    COALESCE(
        c.product_category_name_english,
        'Unknown'
    ) AS category,

    ROUND(SUM(oi.price)::numeric, 2) AS revenue,

    COUNT(DISTINCT oi.order_id) AS total_orders

FROM staging.stg_order_items oi

JOIN staging.stg_products p
    ON oi.product_id = p.product_id

LEFT JOIN staging.stg_categories c
    ON p.product_category_name =
       c.product_category_name

GROUP BY 1

ORDER BY revenue DESC

LIMIT 10;