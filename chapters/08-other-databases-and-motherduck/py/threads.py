from concurrent.futures import ThreadPoolExecutor
import duckdb

con = duckdb.connect("shopduck.duckdb", read_only=True)

def count(category):
    cur = con.cursor()
    q = ("SELECT count(*) FROM orders JOIN products USING (product_id) "
         "WHERE category = ?")
    return category, cur.execute(q, [category]).fetchall()[0][0]

with ThreadPoolExecutor(4) as pool:
    for cat, n in pool.map(count, ["Kitchen", "Toys", "Garden", "Office"]):
        print(cat, n)
