"""Deterministic tests for past-day weather (GET /api/weather?...&date=): no network, no key, no cost.

Run from the repo root:  python3 -m unittest discover tests
"""

import datetime
import json
import sys
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import server  # noqa: E402

DAILY = {"daily": {"time": ["2026-11-23"], "weather_code": [61],
                   "temperature_2m_max": [21.1], "temperature_2m_min": [9.6]}}


def fake_get_json(calls):
    def get_json(url, params):
        calls.append((url, params))
        if url.endswith("/reverse"):
            return [{"name": "New York", "country": "US"}]
        if url.endswith("/direct"):
            return [{"lat": 40.71, "lon": -74.01, "name": "New York", "country": "US"}]
        return DAILY
    return get_json


class FetchPastWeather(unittest.TestCase):
    def test_shape_matches_what_the_app_shows(self):
        calls = []
        with mock.patch.object(server, "get_json", fake_get_json(calls)):
            w = server.fetch_past_weather({"lat": 40.73, "lon": -74.0}, "2026-11-23")
        self.assertEqual((w["tempC"], w["lowC"], w["description"], w["icon"]), (21, 10, "light rain", "10d"))
        self.assertEqual((w["city"], w["date"], w["source"]), ("New York", "2026-11-23", "Open-Meteo"))

    def test_recent_days_use_forecast_api_and_old_days_the_archive(self):
        recent = (datetime.date.today() - datetime.timedelta(days=3)).isoformat()
        for date, expected in ((recent, server.METEO_RECENT_URL), ("2020-05-10", server.METEO_ARCHIVE_URL)):
            calls = []
            with mock.patch.object(server, "get_json", fake_get_json(calls)):
                server.fetch_past_weather({"lat": 40.73, "lon": -74.0}, date)
            self.assertEqual(calls[-1][0], expected)
            self.assertEqual(calls[-1][1]["start_date"], date)

    def test_location_off_falls_back_to_the_default_city(self):
        calls = []
        with mock.patch.object(server, "get_json", fake_get_json(calls)):
            server.fetch_past_weather({"q": "New York,US"}, "2026-11-23")
        self.assertTrue(calls[0][0].endswith("/direct"))
        self.assertEqual(calls[1][1]["latitude"], 40.71)

    def test_missing_data_is_an_error_not_a_crash(self):
        empty = {"daily": {"weather_code": [None], "temperature_2m_max": [None], "temperature_2m_min": [None]}}
        with mock.patch.object(server, "get_json", lambda url, p: [{}] if "geo" in url else empty):
            with self.assertRaises(KeyError):
                server.fetch_past_weather({"lat": 1.0, "lon": 1.0}, "2026-11-23")


class WeatherRoute(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}/api/weather"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def setUp(self):
        server._hits.clear()
        server._all_hits.clear()

    def get(self, query):
        try:
            with urllib.request.urlopen(f"{self.base}?{query}") as res:
                return res.status, json.load(res)
        except urllib.error.HTTPError as e:
            return e.code, json.load(e)

    def test_past_day_returns_open_meteo_weather(self):
        with mock.patch.object(server, "OWM_KEY", "k"), mock.patch.object(server, "get_json", fake_get_json([])):
            status, body = self.get("lat=40.73&lon=-74.00&date=2026-11-23")
        self.assertEqual(status, 200)
        self.assertEqual((body["source"], body["lowC"]), ("Open-Meteo", 10))

    def test_bad_or_future_dates_are_400(self):
        future = (datetime.date.today() + datetime.timedelta(days=5)).isoformat()
        with mock.patch.object(server, "OWM_KEY", "k"):
            for date in ("nope", "2026-13-01", "1900-01-01", future):
                self.assertEqual(self.get(f"lat=40.73&lon=-74.00&date={date}")[0], 400, date)

    def test_past_day_counts_toward_the_weather_rate_limit(self):
        with mock.patch.object(server, "OWM_KEY", ""):
            codes = [self.get("date=2026-11-23")[0] for _ in range(12)]
        self.assertEqual(codes, [503] * 10 + [429] * 2)


if __name__ == "__main__":
    unittest.main()
