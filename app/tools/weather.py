import requests
from langchain_core.tools import tool


@tool
def get_weather(city: str) -> str:
    """Get the current weather conditions and temperature for a given city."""
    try:
        geo_res = requests.get(
            "https://open-meteo.com",
            params={"name": city, "count": 1},
            timeout=10,
        ).json()

        if not geo_res.get("results"):
            return f"Could not find location: {city}"

        loc = geo_res["results"][0]
        lat, lon = loc["latitude"], loc["longitude"]
        resolved_name = f"{loc['name']}, {loc.get('country', '')}"

        w_res = (
            requests.get(
                "https://open-meteo.com",
                params={
                    "latitude": lat,
                    "longitude": lon,
                    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
                },
                timeout=10,
            )
            .json()
            .get("current", {})
        )

        return (
            f"Weather in {resolved_name}: "
            f"Temperature {w_res.get('temperature_2m')}°C, "
            f"Humidity {w_res.get('relative_humidity_2m')}%, "
            f"Wind Speed {w_res.get('wind_speed_10m')} km/h."
        )
    except Exception as e:
        return f"Weather lookup failed for '{city}': {e}"
