import duckdb

con = duckdb.connect("shopduck.duckdb", read_only=True)
delivered = con.table("orders").filter("status = 'delivered'")
top = (delivered.aggregate("customer_id, count(*) AS n", "customer_id")
       .order("n DESC").limit(3))
top.show()
print(top.columns, top.types)
print(top.sql_query()[:120])
print(con.sql("SELECT sum(n) FROM top").fetchall())

changes = con.read_csv("data/raw/products.csv", delimiter=";")
changes.filter("category = 'Toys'").to_parquet("lake/toys.parquet")
print(con.sql("SELECT count(*) FROM 'lake/toys.parquet'").fetchall())
