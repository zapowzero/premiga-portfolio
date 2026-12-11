import duckdb
import sys

EXPECTED_CITIES = 4

# แต่ละ check คือ SQL ที่นับ "แถวที่ผิด" ถ้าได้ 0 = ผ่าน
CHECKS = {
    "pm25 ไม่ติดลบ":
        "SELECT count(*) FROM staging.pm25_hourly WHERE pm25 < 0",
    "pm25 ไม่สูงผิดปกติ (>1000)":
        "SELECT count(*) FROM staging.pm25_hourly WHERE pm25 > 1000",
    "ไม่มีชั่วโมงซ้ำในจังหวัดเดียวกัน":
        "SELECT count(*) FROM (SELECT city, hour_ts FROM staging.pm25_hourly GROUP BY 1, 2 HAVING count(*) > 1)",
    "มีครบทุกจังหวัด":
        f"SELECT {EXPECTED_CITIES} - count(DISTINCT city) FROM staging.pm25_hourly",
    "ข้อมูลใหม่ไม่เกิน 3 ชั่วโมง":
        "SELECT CASE WHEN max(hour_ts) >= now()::TIMESTAMP - INTERVAL 3 HOUR THEN 0 ELSE 1 END FROM staging.pm25_hourly",
}

con = duckdb.connect("air.duckdb", read_only=True)
failed = 0
for name, sql in CHECKS.items():
    bad_rows = con.execute(sql).fetchone()[0]
    if bad_rows == 0:
        print(f"PASS  {name}")
    else:
        print(f"FAIL  {name}  ({bad_rows})")
        failed += 1
con.close()

if failed:
    print(f"\n{failed} check(s) failed")
    sys.exit(1)
print("\nAll checks passed")