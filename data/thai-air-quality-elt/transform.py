import duckdb
from pathlib import Path

con = duckdb.connect("air.duckdb")

for sql_file in sorted(Path("sql").glob("*.sql")):
    print("running", sql_file.name)
    con.execute(sql_file.read_text(encoding="utf-8"))

print(con.sql("SELECT count(*) AS hourly_rows FROM staging.pm25_hourly"))
print(con.sql("SELECT * FROM mart.pm25_daily"))
con.close()