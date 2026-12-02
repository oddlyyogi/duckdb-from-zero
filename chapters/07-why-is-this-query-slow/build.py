"""Rebuild shopduck.duckdb from the raw files: python build.py"""
from pathlib import Path
import time
import duckdb
STEPS = ["schema", "load", "tickets", "reports", "export"]
DB = Path("shopduck.duckdb")
for f in (DB, Path("shopduck.duckdb.wal")):
    f.unlink(missing_ok=True)
Path("lake").mkdir(exist_ok=True)
con = duckdb.connect(str(DB))
for step in STEPS:
    t0 = time.perf_counter()
    con.execute(Path(f"sql/{step}.sql").read_text())
    print(f"ok  {step:<8} {time.perf_counter() - t0:.2f} s")

n = con.sql("SELECT count(*) FROM orders").fetchall()[0][0]
assert n > 0, "no orders loaded"
print(f"built {DB}: {n} orders")
