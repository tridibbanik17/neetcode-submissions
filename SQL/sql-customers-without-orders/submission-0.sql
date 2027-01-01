-- Write your query below
select name from customers where id != all(select customer_id from orders)