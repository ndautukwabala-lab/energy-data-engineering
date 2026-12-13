"""Fetch one page of monthly U.S. electric power operational data."""
import os
import json
from pathlib import Path

import requests

API_URL = "https://api.eia.gov/v2/electricity/electric-power-operational-data/data/"


def extract_data(output=Path("data/sample_raw.json")):
    api_key = os.environ.get("EIA_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Set EIA_API_KEY in your environment before running extract.py.")
    params = [
        ("frequency", "monthly"),
        ("data[0]", "consumption-for-eg"),
        ("data[1]", "generation"),
        ("data[2]", "cost"),
        ("data[3]", "stocks"),
        ("sort[0][column]", "period"),
        ("sort[0][direction]", "desc"),
        ("offset", 0),
        ("length", 5000),
        ("api_key", api_key),
    ]
    try:
        response = requests.get(API_URL, params=params, timeout=30)
    except requests.RequestException:
        # Request exceptions can include query-string credentials.
        raise RuntimeError("EIA request failed. Check connectivity and try again.") from None
    if not 200 <= response.status_code < 300:
        raise RuntimeError(f"EIA returned HTTP {response.status_code}. Check credentials and request parameters.")
    payload = response.json()
    records = payload.get("response", {}).get("data")
    if not isinstance(records, list) or not records:
        raise ValueError("EIA response did not contain an observation page.")
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload), encoding="utf-8")
    print(f"Saved {len(records)} rows. This is one page, not a full extract.")
    return output


if __name__ == "__main__":
    extract_data()
