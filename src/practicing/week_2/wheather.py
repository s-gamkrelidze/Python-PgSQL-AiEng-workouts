
import json
from practicing.week_2.cleint import get_logger
import requests


logger = get_logger(__name__)



URL = "https://api.open-meteo.com/v1/forecast"

params_forecast = {
    "latitude": 41.7151,
    "longitude": 44.8271,
    "hourly": "temperature_2m,relative_humidity_2m,precipitation_probability,wind_speed_10m",
    "forecast_days": 10,
    "timezone": "auto"
}

def get_weather():
    try:
        response = requests.get(URL, params=params_forecast, timeout=10)
        response.raise_for_status()
        data_json_formated = response.json()
        logger.info("Weather forecast request completed with status %s", response.status_code)

    except requests.RequestException as e:
        logger.exception("Weather forecast request failed")
        raise

    return data_json_formated


def forecast_weather_parse(data):
    try:
        hourly = data["hourly"]
        result = []
        for n in range(len(hourly["time"])):
            day = {
                "date": hourly["time"][n],
                "max_temp": hourly["temperature_2m"][n],
                "min_temp": hourly["relative_humidity_2m"][n],
                "rain_probability": hourly["precipitation_probability"][n],
                "wind_10m": hourly["wind_speed_10m"][n],
            }

            result.append(day)
    except (KeyError, TypeError, IndexError):
        logger.exception("Failed to parse weather forecast response")
        raise

    logger.info("Forecast response parsed successfully: %s entries", len(result))
    return result


def validation(data):

    from pydantic import BaseModel, ValidationError, Field, model_validator
    from typing import Annotated
    import datetime

    class validator(BaseModel):
        date: datetime.datetime
        max_temp: Annotated[float, Field(ge=-10, le=40)]
        min_temp: float
        rain_probability: Annotated[float, Field(ge=0, le=100)]
        wind_10m : float

    logger.info("Starting validation for %s forecast entries", len(data))
    try:
        [validator.model_validate(n) for n in data]
        logger.info("Forecast validation passed")

    except ValidationError as e:
        logger.error("Forecast validation failed: %s", e)




