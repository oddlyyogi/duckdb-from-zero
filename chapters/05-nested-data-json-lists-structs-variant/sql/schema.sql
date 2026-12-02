-- shopduck: tables with explicit types and rules

CREATE TYPE order_status AS ENUM (
  'shipped', 'delivered', 'returned', 'cancelled');

CREATE TABLE products (
  product_id INTEGER PRIMARY KEY,
  name       VARCHAR NOT NULL,
  category   VARCHAR NOT NULL,
  price      DECIMAL(10, 2) CHECK (price > 0)
);

CREATE TABLE customers (
  customer_id  INTEGER PRIMARY KEY,
  name         VARCHAR NOT NULL,
  email        VARCHAR NOT NULL,
  signup_date  DATE,
  loyalty_tier VARCHAR,
  city         VARCHAR,
  country      VARCHAR
);

CREATE TABLE orders (
  order_id    BIGINT PRIMARY KEY,
  customer_id INTEGER NOT NULL REFERENCES customers (customer_id),
  product_id  INTEGER NOT NULL REFERENCES products (product_id),
  quantity    INTEGER CHECK (quantity > 0),
  unit_price  DECIMAL(10, 2) NOT NULL,
  discount    DECIMAL(4, 2),
  status      order_status NOT NULL,
  ordered_at  TIMESTAMP NOT NULL,
  channel     VARCHAR
);

CREATE TABLE reviews (
  review_id  INTEGER PRIMARY KEY,
  order_id   BIGINT REFERENCES orders (order_id),
  product_id INTEGER REFERENCES products (product_id),
  rating     TINYINT CHECK (rating BETWEEN 1 AND 5),
  title      VARCHAR,
  body       VARCHAR,
  tags       VARCHAR[],
  meta       STRUCT(device VARCHAR, helpful_votes INTEGER,
                    photos INTEGER)
);


CREATE TABLE events (
  event_id    BIGINT PRIMARY KEY,
  event_at    TIMESTAMPTZ NOT NULL,
  customer_id INTEGER REFERENCES customers (customer_id),
  type        VARCHAR NOT NULL,
  payload     VARIANT
);
