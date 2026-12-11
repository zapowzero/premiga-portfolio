import duckdb
from datetime import datetime
from pathlib import Path

con = duckdb.connect("air.duckdb")
con.execute("CREATE SCHEMA IF NOT EXISTS raw")
con.execute("""
    CREATE TABLE IF NOT EXISTS raw.air_quality (
        file_name TEXT PRIMARY KEY,
        city      TEXT,
        loaded_at TIMESTAMP,
        payload   JSON
    )
""")

already_loaded = {row[0] for row in con.execute("SELECT file_name FROM raw.air_quality").fetchall()}

new_files = 0
for path in sorted(Path("data/raw").glob("*.json")):
    if path.name in already_loaded:
        continue
    city = path.stem.rsplit("_", 2)[0]
    con.execute(
        "INSERT INTO raw.air_quality VALUES (?, ?, ?, ?)",
        [path.name, city, datetime.now(), path.read_text(encoding="utf-8")],
    )
    new_files += 1

print("loaded", new_files, "new files")
for row in con.execute("SELECT city, file_name, loaded_at FROM raw.air_quality ORDER BY city").fetchall():
    print(row)
con.close()