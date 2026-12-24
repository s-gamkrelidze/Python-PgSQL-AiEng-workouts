from typing import Literal, Annotated
from pydantic import Field, BaseModel, field_validator
import requests
import logging
from pathlib import Path



LOG_DIR = Path(__file__).resolve().parent / "logs.log"
LOG_DIR.touch(exist_ok=True)


logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
    handlers=[
        logging.FileHandler(LOG_DIR, encoding='utf-8'),
        logging.StreamHandler()
    ]
)


def get_logger(name : str):# -> logging.Logger:
    return logging.getLogger(name)


def response_request():

    URL = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": 41.7151,
        "longitude": 44.8271,
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "precipitation",
            "wind_speed_10m"
        ],
        "forecast_days": 2,
        "timezone": "Asia/Tbilisi"
    }

    response = requests.get(URL, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()


    return data




class validator(BaseModel): 
    userId : Annotated[int, Field(ge=1)]
    id : Annotated[int, Field(ge=1)]
    title : str 
    body : str


    @field_validator("title")
    def title_pd(cls, data):
        data = data.replace(r"\n", " ")
        return data

    @field_validator("body")
    def body_pd(cls, data):
        data=data.replace(r"\n", " ")
        return data


