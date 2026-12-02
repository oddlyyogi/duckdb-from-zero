import duckdb

a = duckdb.connect("shopduck.duckdb")
b = a.cursor()
a.execute("BEGIN")
a.execute("UPDATE products SET price = price + 1 WHERE product_id = 1")
q = "SELECT price FROM products WHERE product_id = 1"
print("a sees", a.sql(q).fetchall())
print("b sees", b.sql(q).fetchall())
a.execute("COMMIT")
print("b after commit", b.sql(q).fetchall())
