-- Entirely synthetic; each order is one row before joining tags.
PRAGMA foreign_keys = ON;
CREATE TABLE customers(customer_id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL
 REFERENCES customers(customer_id), amount_cents INTEGER NOT NULL CHECK(amount_cents >= 0),
 status TEXT NOT NULL CHECK(status IN ('paid','cancelled')));
CREATE TABLE order_tags(order_id INTEGER NOT NULL REFERENCES orders(order_id),
 tag TEXT NOT NULL, PRIMARY KEY(order_id,tag));
INSERT INTO customers VALUES (1,'A'),(2,'B'),(3,'C');
INSERT INTO orders VALUES (10,1,1000,'paid'),(11,1,2000,'paid'),(12,2,3000,'cancelled');
INSERT INTO order_tags VALUES (10,'new'),(10,'web'),(11,'web');
