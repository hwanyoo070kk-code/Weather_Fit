
import requests


def get_weather(city):
    # 1. 지역 이름으로 위도와 경도 찾기
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "ko",
        "format": "json"
    }

    geo_response = requests.get(geo_url, params=geo_params, timeout=10)
    geo_response.raise_for_status()
    geo_data = geo_response.json()

    if not geo_data.get("results"):
        raise ValueError("지역을 찾을 수 없습니다. 지역명을 확인해 주세요.")

    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]
    city_name = location["name"]

    # 2. 위도와 경도로 현재 날씨 가져오기
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "daily": "precipitation_probability_max",
        "timezone": "auto"
    }

    weather_response = requests.get(
        weather_url,
        params=weather_params,
        timeout=10
    )
    weather_response.raise_for_status()
    data = weather_response.json()

    current = data["current"]

    weather_code = current["weather_code"]

    # 3. 날씨 코드 해석
    weather_descriptions = {
        0: "맑음",
        1: "대체로 맑음",
        2: "부분적으로 흐림",
        3: "흐림",
        45: "안개",
        48: "짙은 안개",
        51: "약한 이슬비",
        53: "이슬비",
        55: "강한 이슬비",
        61: "약한 비",
        63: "비",
        65: "강한 비",
        71: "약한 눈",
        73: "눈",
        75: "강한 눈",
        80: "소나기",
        81: "강한 소나기",
        82: "매우 강한 소나기",
        95: "뇌우",
        96: "우박을 동반한 뇌우",
        99: "강한 우박을 동반한 뇌우"
    }

    description = weather_descriptions.get(
        weather_code, "날씨 정보 확인 필요"
    )

    return {
        "city": city_name,
        "temperature": current["temperature_2m"],
        "feels_like": current["apparent_temperature"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"],
        "precipitation": current["precipitation"],
        "weather_code": weather_code,
        "description": description,
        "rain_probability": data["daily"][
            "precipitation_probability_max"
        ][0]
    }
