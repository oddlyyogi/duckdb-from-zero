import duckdb

con = duckdb.connect("shopduck.duckdb", read_only=True)

# a query, shown as a table
con.sql("FROM orders SELECT status, count(*) AS n GROUP BY ALL").show()

# rows as Python tuples
rows = con.sql("SELECT name, price FROM products LIMIT 3").fetchall()
print(rows)

# parameters: values travel separately from the SQL
sql = "SELECT count(*) FROM orders WHERE customer_id = ? AND status = ?"
print(con.execute(sql, [400, "delivered"]).fetchall())
named = "SELECT count(*) FROM orders WHERE customer_id = $c"
print(con.execute(named, {"c": 400}).fetchall())

# 2.0: an unfinished result blocks the connection
first = con.execute("SELECT order_id FROM orders LIMIT 1").fetchall()[0]
print(first)
print(con.sql("SELECT 1").fetchall())
