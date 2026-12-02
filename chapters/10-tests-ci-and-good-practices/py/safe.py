import duckdb

con = duckdb.connect("shopduck.duckdb")
q = "SELECT ordered_at, unit_price, status FROM orders LIMIT 1"
print(con.execute(q).fetchall())

q = "SELECT count(*) FROM orders WHERE status IN (SELECT unnest(?))"
print(con.execute(q, [["returned", "cancelled"]]).fetchall())

before = con.sql("SELECT count(*) FROM tickets").fetchall()[0][0]
con.begin()
try:
    add = "INSERT INTO tickets (order_id, subject) VALUES (?, ?)"
    con.execute(add, [5, "Lost parcel"])
    con.execute(add, [999999, "No such order"])
    con.commit()
except duckdb.Error as e:
    con.rollback()
    print("rolled back:", str(e)[:60])
print(before, con.sql("SELECT count(*) FROM tickets").fetchall()[0][0])
