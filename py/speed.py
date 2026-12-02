import time
import duckdb

con = duckdb.connect()
con.execute("CREATE TABLE t (i INTEGER, s VARCHAR)")
rows = [(i, f"row {i}") for i in range(20000)]
t0 = time.perf_counter()
con.executemany("INSERT INTO t VALUES (?, ?)", rows)
t1 = time.perf_counter()
with con.appender("t") as ap:
    ap.append_rows(rows)
t2 = time.perf_counter()
print(f"executemany {t1 - t0:.2f} s, appender {t2 - t1:.3f} s")
