# ClientBridge — Week 2 ClientBridge

A professional, config-driven client weather dashboard using the public Open-Meteo geocoding and forecast APIs. No API key is required.

## Quick start
1. Use Python 3.10 or newer.
2. Create and activate a virtual environment: `python -m venv .venv`
3. Install: `pip install -r requirements.txt`
4. Start: `streamlit run app.py`
5. Select **Refresh data** to fetch live conditions.

## Configuration
Edit `config.json`. Required top-level keys: `client_name`, `items`, and `preferences`. Each item has `type: "weather"` and a non-empty `city`. Preferences support `units` (`celsius` or `fahrenheit`) and `refresh_interval_seconds` (30–3600). Duplicate cities and unsupported item types are rejected with clear errors.

## Tests
Run `python -m unittest discover -s tests -v`. Tests mock HTTP responses and do not require internet access.

## Provider
Open-Meteo: https://open-meteo.com/ and https://open-meteo.com/en/docs. Provider availability and rate limits are outside this project's control.
