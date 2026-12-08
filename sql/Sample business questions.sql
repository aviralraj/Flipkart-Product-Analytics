que-1:Find the total number of product listings and the average customer rating.

USE flipkart_analytics;

SELECT
    COUNT(*) AS total_products,
    ROUND(AVG(rating), 2) AS average_rating
FROM flipkart_products;

que-2:Find the minimum, maximum, and average retail price.

SELECT
    MIN(retail_price) AS minimum_price,
    MAX(retail_price) AS maximum_price,
    ROUND(AVG(retail_price), 2) AS average_price
FROM flipkart_products;

que-3: Find the minimum, maximum, and average calculated discount percentage

SELECT
    MIN(discount_percentage) AS minimum_discount,
    MAX(discount_percentage) AS maximum_discount,
    ROUND(AVG(discount_percentage), 2) AS average_discount
FROM flipkart_products;

que-4: Find products with a calculated discount percentage greater than 30%

SELECT
    product_id,product_name,category,retail_price,discount_price,discount_percentage
FROM flipkart_products
WHERE discount_percentage > 30
ORDER BY discount_percentage DESC;

que-5: Find products with a customer rating of 4.0 or higher.

SELECT
    product_id,product_name,category,brand,rating,num_reviews
FROM flipkart_products
WHERE rating >= 4
ORDER BY rating DESC;

que-6: Find the number of product listings in each category and subcategory

SELECT
    category,sub_category,
    COUNT(*) AS total_products
FROM flipkart_products
GROUP BY category, sub_category
ORDER BY category, total_products DESC;

que-7: Find the average calculated discount percentage for each category.

SELECT
    category,
    ROUND(AVG(discount_percentage), 2) AS average_discount
FROM flipkart_products
GROUP BY category
ORDER BY average_discount DESC;

que-8: Find categories having more than 100 product listings.

SELECT
    category,
    COUNT(*) AS total_products
FROM flipkart_products
GROUP BY category
HAVING COUNT(*) > 100
ORDER BY total_products DESC;

que-9: Find brands having more than 10 product listings.

SELECT
    brand,
    COUNT(*) AS total_products
FROM flipkart_products
GROUP BY brand
HAVING COUNT(*) > 10
ORDER BY total_products DESC;

que-10: Find the top 10 products with the highest calculated discount percentage.

SELECT
    product_id,product_name,brand,retail_price,discount_price,discount_percentage
FROM flipkart_products
ORDER BY discount_percentage DESC
LIMIT 10;