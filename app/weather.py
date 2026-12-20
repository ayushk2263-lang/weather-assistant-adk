
import os
import json
import time
import logging
from collections import OrderedDict
from threading import Lock
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError
from datetime import datetime
from zoneinfo import ZoneInfo

logger = logging.getLogger(__name__)

CACHE_TTL = 600
MAX_CACHE_SIZE = 256
COOLDOWN = 300

cache = OrderedDict()
cache_lock = Lock()
primary_blocked_until = 0


def fetch(url, params):
    target = url + "?" + urlencode(params)

    for attempt in range(2):
        try:
            with urlopen(target, timeout=8) as response:
                return json.load(response)

        except HTTPError as error:
            # Do not immediately retry rate-limited requests.
            if error.code not in (500, 502, 503, 504):
                raise

            if attempt == 1:
                raise

        except (URLError, TimeoutError):
            if attempt == 1:
                raise

        time.sleep(1)


# Convert WeatherAPI condition codes into approximate
# WMO codes used by the existing frontend.
WEATHER_CODES = {
    1000: 0,
    1003: 2,
    1006: 3,
    1009: 3,
    1030: 45,
    1063: 61,
    1066: 71,
    1069: 73,
    1072: 56,
    1087: 95,
    1114: 73,
    1117: 75,
    1135: 45,
    1147: 48,
    1150: 51,
    1153: 53,
    1168: 56,
    1171: 57,
    1180: 61,
    1183: 61,
    1186: 63,
    1189: 63,
    1192: 65,
    1195: 65,
    1198: 66,
    1201: 67,
    1204: 73,
    1207: 75,
    1210: 71,
    1213: 71,
    1216: 73,
    1219: 73,
    1222: 75,
    1225: 75,
    1237: 77,
    1240: 80,
    1243: 81,
    1246: 82,
    1249: 85,
    1252: 86,
    1255: 85,
    1258: 86,
    1261: 77,
    1264: 77,
    1273: 95,
    1276: 95,
    1279: 95,
    1282: 95
}


def weather_code(condition):
    return WEATHER_CODES.get(condition["code"], -1)


# Primary provider: Open-Meteo
def locate(city):
    data = fetch(
        "https://geocoding-api.open-meteo.com/v1/search",
        {
            "name": city,
            "count": 5,
            "language": "en",
            "format": "json"
        }
    )

    if not data.get("results"):
        raise ValueError(
            "City not found. Try a nearby city."
        )

    return data["results"][0]


def open_meteo_weather(city):
    p = locate(city)

    d = fetch(
        "https://api.open-meteo.com/v1/forecast",
        {
            "latitude": p["latitude"],
            "longitude": p["longitude"],
            "timezone": "auto",
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "weather_code,"
                "wind_speed_10m,"
                "precipitation,"
                "is_day,"
                "wind_direction_10m"
            ),
            "hourly": (
                "temperature_2m,"
                "precipitation_probability"
            ),
            "daily": (
                "sunrise,sunset,weather_code,"
                "temperature_2m_max,"
                "temperature_2m_min,"
                "precipitation_probability_max"
            ),
            "forecast_days": 7
        }
    )

    return {
        "location": p["name"] + ", " + p.get("country", ""),
        "timezone": d["timezone"],
        "local_time": datetime.now(
            ZoneInfo(d["timezone"])
        ).isoformat(),
        "current": d["current"],
        "daily": d["daily"],
        "hourly": d["hourly"],
        "units": d["current_units"],
        "provider": "Open-Meteo"
    }


# Convert astronomy times to ISO date-time format.
def solar_time(date, value):
    try:
        parsed = datetime.strptime(value, "%I:%M %p")
        return date + "T" + parsed.strftime("%H:%M")
    except (ValueError, TypeError):
        return ""


# Secondary provider: WeatherAPI
def weatherapi_weather(city):
    api_key = os.getenv("WEATHER_API_KEY")

    if not api_key:
        raise RuntimeError("Backup provider is not configured.")

    try:
        d = fetch(
            "https://api.weatherapi.com/v1/forecast.json",
            {
                "key": api_key,
                "q": city,
                "days": 3,
                "aqi": "no",
                "alerts": "no"
            }
        )

    except HTTPError as error:
        status = error.code

        try:
            body = json.load(error)
            code = body.get("error", {}).get("code")
        except Exception:
            code = None

        if code == 1006:
            raise ValueError(
                "City not found. Try a nearby city."
            ) from None

        # Do not expose the API key in error logs.
        raise RuntimeError(
            f"Backup provider failed (HTTP {status})."
        ) from None

    except Exception:
        raise RuntimeError(
            "Backup provider connection failed."
        ) from None

    loc = d["location"]
    current = d["current"]

    forecast = d["forecast"]["forecastday"]

    daily = {
        "time": [],
        "sunrise": [],
        "sunset": [],
        "weather_code": [],
        "temperature_2m_max": [],
        "temperature_2m_min": [],
        "precipitation_probability_max": []
    }

    hourly = {
        "time": [],
        "temperature_2m": [],
        "precipitation_probability": []
    }

    for item in forecast:
        day = item["day"]
        astro = item["astro"]
        date = item["date"]

        daily["time"].append(date)
        daily["sunrise"].append(
            solar_time(date, astro["sunrise"])
        )
        daily["sunset"].append(
            solar_time(date, astro["sunset"])
        )
        daily["weather_code"].append(
            weather_code(day["condition"])
        )
        daily["temperature_2m_max"].append(
            day["maxtemp_c"]
        )
        daily["temperature_2m_min"].append(
            day["mintemp_c"]
        )
        daily["precipitation_probability_max"].append(
            max(
                int(day["daily_chance_of_rain"]),
                int(day["daily_chance_of_snow"])
            )
        )

        for hour in item["hour"]:
            hourly["time"].append(
                hour["time"].replace(" ", "T")
            )
            hourly["temperature_2m"].append(
                hour["temp_c"]
            )
            hourly["precipitation_probability"].append(
                max(
                    int(hour["chance_of_rain"]),
                    int(hour["chance_of_snow"])
                )
            )

    return {
        "location": loc["name"] + ", " + loc["country"],
        "timezone": loc["tz_id"],
        "local_time": datetime.now(
            ZoneInfo(loc["tz_id"])
        ).isoformat(),

        "current": {
            "time": current["last_updated"].replace(" ", "T"),
            "temperature_2m": current["temp_c"],
            "relative_humidity_2m": current["humidity"],
            "apparent_temperature": current["feelslike_c"],
            "weather_code": weather_code(current["condition"]),
            "wind_speed_10m": current["wind_kph"],
            "precipitation": current["precip_mm"],
            "is_day": current["is_day"],
            "wind_direction_10m": current["wind_degree"]
        },

        "daily": daily,
        "hourly": hourly,

        "units": {
            "time": "iso8601",
            "temperature_2m": "°C",
            "relative_humidity_2m": "%",
            "apparent_temperature": "°C",
            "weather_code": "wmo code",
            "wind_speed_10m": "km/h",
            "precipitation": "mm",
            "is_day": "",
            "wind_direction_10m": "°"
        },

        "provider": "WeatherAPI"
    }


# Cache and automatic provider failover
def weather(city):
    global primary_blocked_until

    city = city.strip()

    if not city:
        raise ValueError("Enter a city name.")

    cache_key = city.casefold()
    now = time.monotonic()

    with cache_lock:
        if cache_key in cache:
            saved_at, saved_data = cache[cache_key]

            if now - saved_at < CACHE_TTL:
                cache.move_to_end(cache_key)
                return {
                    **saved_data,
                    "cached": True,
                    "local_time": datetime.now(
                        ZoneInfo(saved_data["timezone"])
                    ).isoformat()
                }

            del cache[cache_key]

    result = None
    city_not_found = False

    # Try the primary provider unless it is in cooldown.
    if now >= primary_blocked_until:

        try:
            result = open_meteo_weather(city)

        except HTTPError as error:
            logger.warning(
                "Open-Meteo returned HTTP %s",
                error.code
            )

            if error.code == 429:
                retry_after = error.headers.get(
                    "Retry-After", ""
                )
                delay = (
                    max(COOLDOWN, int(retry_after))
                    if retry_after.isdigit()
                    else COOLDOWN
                )

                primary_blocked_until = (
                    time.monotonic() + delay
                )

        except ValueError:
            city_not_found = True

        except Exception as error:
            logger.warning(
                "Open-Meteo unavailable: %s",
                type(error).__name__
            )

    # Automatically switch to WeatherAPI.
    if result is None:
        if not os.getenv("WEATHER_API_KEY") and city_not_found:
            raise ValueError(
                "City not found. Try a nearby city."
            )

        result = weatherapi_weather(city)

    result["cached"] = False

    with cache_lock:
        cache[cache_key] = (
            time.monotonic(),
            result
        )

        cache.move_to_end(cache_key)

        while len(cache) > MAX_CACHE_SIZE:
            cache.popitem(last=False)

    return result
