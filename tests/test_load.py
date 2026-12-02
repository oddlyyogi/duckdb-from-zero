import pytest


@pytest.mark.parametrize("table, expected", [
    ("orders", 20168),  # 20000 nightly + 168 from late exports
    ("customers", 1000),
    ("products", 50),
    ("reviews", 3000),
])
def test_row_counts(scalar, table, expected):
    assert scalar(f"SELECT count(*) FROM {table}") == expected


def test_late_exports_bring_channel(scalar):
    sql = "SELECT count(*) FROM orders WHERE channel IS NOT NULL"
    assert scalar(sql) == 115


def test_latin1_names_survive(scalar):
    names = scalar("SELECT string_agg(city, ',' ORDER BY city) "
                   "FROM stores_de")
    assert names == "Düsseldorf,Köln,München,Zürich"
