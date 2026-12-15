-- Synthetic orders; NULL amount means unknown, not zero.
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    status TEXT CHECK (status IN ('paid', 'pending')),
    amount_cents INTEGER CHECK (amount_cents >= 0)
);
INSERT INTO orders VALUES
    (1, 'paid', 1200),
    (2, 'paid', 0),
    (3, 'paid', NULL),
    (4, 'pending', 800),
    (5, 'pending', NULL),
    (6, NULL, 400);
