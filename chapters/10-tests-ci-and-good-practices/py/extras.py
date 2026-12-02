import duckdb

with duckdb.connect("shopduck.duckdb", read_only=True) as con:
    orders = con.table("orders")
    products = con.table("products")
    joined = orders.join(products, "product_id")
    per_cat = (joined.aggregate("category, count(*) AS n", "category")
                     .order("n DESC"))
    per_cat.show()
    per_cat.write_csv("lake/orders_per_category.csv")

csv = "lake/orders_per_category.csv"
print(duckdb.sql(f"SELECT count(*) FROM '{csv}'").fetchall())
