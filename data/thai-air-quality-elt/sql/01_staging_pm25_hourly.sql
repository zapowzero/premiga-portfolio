-- แกะ JSON ออกเป็น 1 แถวต่อ 1 ชั่วโมงต่อ 1 จังหวัด
CREATE SCHEMA IF NOT EXISTS staging;

CREATE OR REPLACE TABLE staging.pm25_hourly AS
WITH unpacked AS (
    SELECT
        city,
        loaded_at,
        unnest(from_json(payload -> '$.hourly.time',  '["VARCHAR"]')) AS hour_text,
        unnest(from_json(payload -> '$.hourly.pm2_5', '["DOUBLE"]'))  AS pm25
    FROM raw.air_quality
),
ranked AS (
    SELECT
        *,
        row_number() OVER (PARTITION BY city, hour_text ORDER BY loaded_at DESC) AS rn
    FROM unpacked
)
SELECT
    city,
    CAST(hour_text AS TIMESTAMP) AS hour_ts,
    pm25
FROM ranked
WHERE rn = 1
  AND pm25 IS NOT NULL
  AND CAST(hour_text AS TIMESTAMP) <= now()::TIMESTAMP;