-- Synthetic teaching data; not customer or portfolio research data.
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    category TEXT NOT NULL,
    amount_cents INTEGER NOT NULL CHECK (amount_cents >= 0),
    status TEXT NOT NULL CHECK (status IN ('paid', 'cancelled'))
);
INSERT INTO orders VALUES
    (1, 'Analytics', 4000, 'paid'),
    (2, 'Analytics', 6000, 'paid'),
    (3, 'Robotics', 7500, 'paid'),
    (4, 'Robotics', 5500, 'paid'),
    (5, 'Mobility', 9999, 'paid'),
    (6, 'Tools', 4999, 'paid'),
    (7, 'Tools', 5000, 'paid'),
    (8, 'Analytics', 99999, 'cancelled'),
    (9, 'Cancelled-only', 100000, 'cancelled');
