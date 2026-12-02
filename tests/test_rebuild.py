from conftest import build

FINGERPRINT = """
SELECT count(*), bit_xor(hash(t)) FROM {} t
"""


def test_rebuild_gives_identical_data(tmp_path):
    first = build(tmp_path / "first.duckdb")
    second = build(tmp_path / "second.duckdb")
    for table in ["orders", "customers", "products", "reviews"]:
        sql = FINGERPRINT.format(table)
        assert first.sql(sql).fetchall() == second.sql(sql).fetchall()
