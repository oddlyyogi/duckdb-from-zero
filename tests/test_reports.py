from decimal import Decimal
import pytest

from conftest import ROOT


@pytest.mark.parametrize("args, expected", [
    ("10.00, 3, 0.10", Decimal("27.00")),
    ("10.00, 3, NULL", Decimal("30.00")),
])
def test_net_value(scalar, args, expected):
    assert scalar(f"SELECT net_value({args})") == expected


def test_top_customer(con):
    rows = con.sql("FROM top_customers(3)").fetchall()
    assert rows[0] == (400, Decimal("3739.20"))
    assert len(rows) == 3


def test_order_lines_keep_every_order(scalar):
    assert scalar("SELECT count(*) FROM order_lines") == 20168


def test_reports_can_run_twice(con, scalar):
    before = scalar("SELECT sum(net) FROM order_lines")
    con.execute((ROOT / "sql" / "reports.sql").read_text())
    assert scalar("SELECT sum(net) FROM order_lines") == before


def test_sql_checks_pass(con):
    con.execute((ROOT / "sql" / "checks.sql").read_text())
