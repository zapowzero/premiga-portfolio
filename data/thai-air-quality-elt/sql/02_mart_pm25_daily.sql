-- สรุปรายวันต่อจังหวัด เทียบมาตรฐานไทย (ค่าเฉลี่ย 24 ชม. ไม่เกิน 37.5 µg/m³)
CREATE SCHEMA IF NOT EXISTS mart;

CREATE OR REPLACE TABLE mart.pm25_daily AS
SELECT
    city,
    CAST(hour_ts AS DATE)  AS day,
    round(avg(pm25), 1)    AS avg_pm25,
    max(pm25)              AS max_pm25,
    count(*)               AS n_hours,
    CASE WHEN avg(pm25) > 37.5 THEN 'over standard' ELSE 'ok' END AS status,
    count(*) = 24          AS is_complete_day
FROM staging.pm25_hourly
GROUP BY city, CAST(hour_ts AS DATE)
ORDER BY city, day;