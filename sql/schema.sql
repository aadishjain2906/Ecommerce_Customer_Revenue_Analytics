CREATE TABLE customers (
 customer_id INT PRIMARY KEY, age INT, gender VARCHAR(20), region VARCHAR(30), acquisition_channel VARCHAR(30));
CREATE TABLE products (
 product_id INT PRIMARY KEY, category VARCHAR(50), unit_price NUMERIC(12,2));
CREATE TABLE orders (
 order_id INT PRIMARY KEY, customer_id INT REFERENCES customers(customer_id),
 product_id INT REFERENCES products(product_id), order_date DATE, quantity INT,
 unit_price NUMERIC(12,2), discount_pct NUMERIC(5,2), gross_revenue NUMERIC(14,2),
 discount_amount NUMERIC(14,2), net_revenue NUMERIC(14,2), payment_method VARCHAR(30));
