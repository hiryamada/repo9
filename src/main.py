import random
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="天気予報API")

WEATHER_CONDITIONS = ["晴れ", "曇り", "雨", "雪", "霧"]


class WeatherResponse(BaseModel):
    region: str
    weather: str
    min_temp: int
    max_temp: int


@app.get("/weather/{region}", response_model=WeatherResponse)
def get_weather(region: str) -> WeatherResponse:
    """指定した地域の天気情報を返します。"""
    weather = random.choice(WEATHER_CONDITIONS)
    min_temp = random.randint(-10, 25)
    max_temp = min(min_temp + random.randint(1, 20), 45)
    return WeatherResponse(
        region=region,
        weather=weather,
        min_temp=min_temp,
        max_temp=max_temp,
    )
