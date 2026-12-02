import statistics, time
import duckdb

con = duckdb.connect("bench.duckdb", read_only=True)
Q = ("SELECT count(*), sum(quantity) FROM {t} "
     "WHERE ordered_at >= '2026-11-01'")

def run(table):
    t0 = time.perf_counter()
    con.execute(Q.format(t=table)).fetchall()
    return time.perf_counter() - t0

for table in ("orders", "orders_sorted"):
    run(table)
    times = [run(table) for _ in range(15)]
    print(f"{table:<14} median {statistics.median(times) * 1000:.1f} ms")
