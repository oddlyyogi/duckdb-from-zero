CREATE SEQUENCE ticket_id START 1;

CREATE TABLE tickets (
  ticket_id BIGINT DEFAULT nextval('ticket_id') PRIMARY KEY,
  order_id  BIGINT REFERENCES orders (order_id),
  subject   VARCHAR NOT NULL
);

INSERT INTO tickets (order_id, subject)
VALUES (2, 'Where is my parcel?'), (3, 'Wrong colour')
RETURNING ticket_id, subject;
