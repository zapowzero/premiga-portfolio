import requests
from datetime import datetime
from pathlib import Path

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

CITIES = {
    "bangkok":    (13.75, 100.50),
    "khon_kaen":  (16.44, 102.83),
    "bueng_kan":  (18.36, 103.65),
    "chiang_mai": (18.79, 98.98),
}

raw_dir = Path("data/raw")
raw_dir.mkdir(parents=True, exist_ok=True)
run_time = datetime.now().strftime("%Y%m%d_%H%M%S")

for city, (lat, lon) in CITIES.items():
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm2_5",
        "past_days": 3,
        "timezone": "Asia/Bangkok",
    }
    response = requests.get(URL, params=params, timeout=30)
    response.raise_for_status()

    file_path = raw_dir / f"{city}_{run_time}.json"
    file_path.write_text(response.text, encoding="utf-8")
    print("saved", file_path)