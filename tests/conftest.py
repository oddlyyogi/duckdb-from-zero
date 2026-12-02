"""Shared fixtures: a fresh shop database, built from the raw files."""
from pathlib import Path
import duckdb
import pytest

ROOT = Path(__file__).resolve().parent.parent
STEPS = ["schema", "load", "tickets", "reports"]


def build(path):
    """Run the build's SQL files into a new database file."""
    con = duckdb.connect(str(path))
    for step in STEPS:
        con.execute((ROOT / "sql" / f"{step}.sql").read_text())
    return con


@pytest.fixture(scope="session")
def con(tmp_path_factory):
    """One database for the whole test run, in a temporary folder."""
    db = build(tmp_path_factory.mktemp("shop") / "test.duckdb")
    yield db
    db.close()


@pytest.fixture(scope="session")
def scalar(con):
    """Run a query and return its single value."""
    return lambda sql: con.sql(sql).fetchall()[0][0]
