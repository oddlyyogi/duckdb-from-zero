import subprocess
import duckdb

con = duckdb.connect("shopduck.duckdb")
r = subprocess.run(["duckdb", "shopduck.duckdb", "-c", "SELECT 1"],
                   capture_output=True, text=True)
print(r.stderr.split(" held in")[0])
