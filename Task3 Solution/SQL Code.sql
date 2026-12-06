CREATE TABLE retail_sales (
    order_id VARCHAR(30),
    date DATE,
    customer_id VARCHAR(30),
    product VARCHAR(100),
    quantity INTEGER,
    unit_price NUMERIC(10,2),
    shipping_address VARCHAR(150),
    payment_method VARCHAR(50),
    order_status VARCHAR(50),
    tracking_number VARCHAR(50),
    items_in_cart INTEGER,
    coupon_code VARCHAR(50),
    referral_source VARCHAR(50),
    total_price NUMERIC(10,2)
);

--Activity 1: Basic Queries of retrieving all

--retrieve all records
select * from retail_sales;
--retrieve selected columns
select customer_id, quantity, payment_method from retail_sales



--Activity 2:Find records using specific conditions (Filtering Using WHERE)

--Order with total price greater than 1000
select * from retail_sales where total_price>=1000
--Order with Debit Card as Payment Method
select * from retail_sales where payment_method='Debit Card';
--Order with  quantity greater than 100
select * from retail_sales where quantity>3;



--Activity 3: Find highest and lowest values (Sorting using ORDER BY)

--Selecting top 10 Orders as per Quantity
select * from retail_sales order by quantity desc limit 10;
--Retieving 5 bottom orders as per Total_price
select * from retail_sales order by total_price limit 5;



--Activity 4: Using Aggregate Functions sum(), count(), average()

--Find total revenue collected in the dateset
Select sum(total_price) as revenue from retail_sales;
--Find total number of orders
Select count(order_id) as total_orders from retail_sales;
--Find total number unique customers that ordered
select count(distinct(customer_id)) as total_customers from retail_sales;
--Finding average of quantity
select avg(quantity) as avg_quantity from retail_sales;



--Activity 5: Group data by categories

--Retrieve total price with respects to each payment method
Select payment_method, sum(total_price) as total_price from retail_sales group by payment_method; 
--Finding count of orders for each Order Status
Select order_status, count(order_status) as total_orders from retail_sales group by order_status; 



--Activity 6: Filter group results using HAVING

--Retrieve each payment whose revenue is greater than 250000 method
Select payment_method, sum(total_price) as total_price from retail_sales group by payment_method
having sum(total_price)>250000;



--Activity 7: Percentage contribution

--Calculate how much each payment method contributes to total revenue.
Select payment_method, sum(total_price) as revenue,
    ROUND(
        sum(total_price) * 100.0 /
        (Select sum(total_price) from retail_sales),
         2
    ) as revenue_percentage
from retail_sales
group by payment_method;



--Activity 8: Data based Analysis

--Analyze revenue by month or year using your date column
Select DATE_TRUNC('month', "date") as month,
    sum(total_price) as monthly_revenue
from retail_sales
group by DATE_TRUNC('month', "date")
order by month;



