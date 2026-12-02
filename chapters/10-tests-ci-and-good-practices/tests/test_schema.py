import duckdb
import pytest

BAD_ROWS = {
    "price must be positive":
        "INSERT INTO products VALUES (99, 'Free Duck', 'Toys', 0)",
    "customer needs a name":
        "INSERT INTO customers (customer_id, email) VALUES (5000, 'x')",
    "order needs a known customer":
        "INSERT INTO orders VALUES (30000, 9999, 1, 1, 5.00, NULL, "
        "'shipped', TIMESTAMP '2026-01-01 10:00', NULL)",
    "rating is 1 to 5":
        "INSERT INTO reviews (review_id, rating) VALUES (9999, 6)",
}


@pytest.mark.parametrize("sql", BAD_ROWS.values(), ids=BAD_ROWS.keys())
def test_bad_row_is_rejected(con, sql):
    with pytest.raises(duckdb.ConstraintException):
        con.execute(sql)
