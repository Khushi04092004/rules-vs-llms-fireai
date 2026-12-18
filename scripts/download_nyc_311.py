"""Stream a stable set of NYC 311 fields for calendar-year 2023 to CSV."""
import argparse
import csv
import time
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"
START = "2023-01-01T00:00:00"
END = "2024-01-01T00:00:00"
# Explicit columns keep CSV headers stable across API pages and dataset schema updates.
FIELDS = [
    "unique_key", "created_date", "closed_date", "agency", "agency_name",
    "complaint_type", "descriptor", "location_type", "incident_zip",
    "incident_address", "street_name", "cross_street_1", "cross_street_2",
    "intersection_street_1", "intersection_street_2", "address_type", "city",
    "landmark", "facility_type", "status", "due_date", "resolution_description",
    "resolution_action_updated_date", "community_board", "bbl", "borough",
    "x_coordinate_state_plane", "y_coordinate_state_plane",
    "open_data_channel_type", "park_facility_name", "park_borough",
    "vehicle_type", "taxi_company_borough", "taxi_pick_up_location",
    "bridge_highway_name", "bridge_highway_direction", "road_ramp",
    "bridge_highway_segment", "latitude", "longitude", "location",
]


def download(output="data/nyc_311_2023.csv", page_size=10000, pause=0.15):
    if page_size < 1 or page_size > 50000:
        raise ValueError("page_size must be between 1 and 50000")
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    offset = total = 0
    retry = Retry(total=5, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
    with requests.Session() as session:
        session.mount("https://", HTTPAdapter(max_retries=retry))
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS, extrasaction="ignore")
            writer.writeheader()
            while True:
                params = {
                    "$where": f"created_date >= '{START}' AND created_date < '{END}'",
                    "$select": ",".join(FIELDS),
                    "$limit": page_size,
                    "$offset": offset,
                    "$order": "unique_key",
                }
                response = session.get(URL, params=params, timeout=120)
                response.raise_for_status()
                batch = response.json()
                if not batch:
                    break
                writer.writerows(batch)
                total += len(batch)
                offset += len(batch)
                print(f"Written {total:,} rows", flush=True)
                if len(batch) < page_size:
                    break
                time.sleep(pause)
    if not total:
        path.unlink(missing_ok=True)
        raise RuntimeError("API returned no rows; verify network and retry.")
    print(f"Saved {total:,} rows to {path}")
    return total


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="data/nyc_311_2023.csv")
    parser.add_argument("--page-size", type=int, default=10000)
    args = parser.parse_args()
    download(args.output, args.page_size)
