import datetime, random
import duckdb

con = duckdb.connect("shopduck.duckdb")
rng = random.Random(7)
now = datetime.datetime(2026, 11, 30, 18, 0)

with con.appender("stock") as ap:
    for pid in range(1, 51):
        ap.append_row(pid, rng.randint(0, 200), now)

# a recount of three products: upsert on the primary key
with con.appender("stock", action="upsert") as ap:
    ap.append_rows([(1, 0, now), (2, 15, now), (3, 999, now)])

with con.appender("stock", action="delete", key=["product_id"]) as ap:
    ap.append_row(50)

print(con.sql("SELECT count(*) FROM stock").fetchall())
print(con.sql("FROM stock WHERE product_id <= 3 ORDER BY 1").fetchall())
