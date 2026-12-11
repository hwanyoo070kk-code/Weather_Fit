
def recommend_outfit(weather, cold_sensitivity, style, occasion):
    # 체감온도를 기준으로 옷차림 판단
    temperature = weather["feels_like"]

    # 추위 민감도 반영
    if cold_sensitivity == "추위를 많이 탐":
        temperature += 3
    elif cold_sensitivity == "더위를 많이 탐":
        temperature -= 3

    # 기온에 따른 옷차림
    if temperature < 0:
        top = "두꺼운 니트 또는 기모 맨투맨"
        bottom = "기모 바지"
        outer = "롱패딩 또는 두꺼운 패딩"
        extra = ["목도리", "장갑", "두꺼운 양말"]

    elif temperature < 7:
        top = "니트 또는 맨투맨"
        bottom = "두꺼운 긴바지"
        outer = "패딩 또는 두꺼운 코트"
        extra = ["목도리"]

    elif temperature < 13:
        top = "맨투맨 또는 긴팔 티셔츠"
        bottom = "청바지 또는 면바지"
        outer = "자켓 또는 가벼운 코트"
        extra = []

    elif temperature < 19:
        top = "긴팔 티셔츠 또는 얇은 니트"
        bottom = "청바지 또는 슬랙스"
        outer = "가디건 또는 얇은 자켓"
        extra = []

    elif temperature < 25:
        top = "반팔 티셔츠 또는 얇은 셔츠"
        bottom = "청바지 또는 면바지"
        outer = "필요하면 얇은 가디건"
        extra = []

    else:
        top = "반팔 티셔츠 또는 민소매"
        bottom = "반바지 또는 얇은 바지"
        outer = "외투 없이 가볍게"
        extra = ["선글라스", "모자"]

    # 스타일에 따른 추천 문구
    style_messages = {
        "캐주얼": "편안하고 자연스러운 캐주얼 스타일을 추천합니다.",
        "스트릿": "개성 있고 활동적인 스트릿 스타일을 추천합니다.",
        "댄디": "깔끔하고 단정한 댄디 스타일을 추천합니다.",
        "스포티": "편안하고 활동하기 좋은 스포티 스타일을 추천합니다."
    }

    # 외출 목적에 따른 추천 문구
    occasion_messages = {
        "학교": "장시간 활동해도 편안한 옷차림이 좋습니다.",
        "데이트": "깔끔하면서도 포인트가 있는 옷차림을 추천합니다.",
        "운동": "움직임이 편한 기능성 의류를 추천합니다.",
        "일상": "일상생활에서 편하게 입을 수 있는 옷차림이 좋습니다.",
        "면접": "단정하고 깔끔한 셔츠와 슬랙스 조합을 추천합니다."
    }

    # 비와 눈에 대비
    if weather["rain_probability"] >= 40:
        extra.append("우산")

    if weather["wind_speed"] >= 20:
        extra.append("바람막이 또는 방풍 외투")

    # 운동 목적일 때 신발 변경
    if occasion == "운동":
        shoes = "운동화"
    else:
        shoes = "편안한 스니커즈"

    # 면접일 때 추천 의상 조정
    if occasion == "면접":
        top = "깔끔한 셔츠"
        bottom = "슬랙스"
        outer = "단정한 자켓"
        shoes = "단정한 구두"

    # 추천 이유
    reasons = [
        f"체감온도를 기준으로 옷차림을 결정했습니다.",
        f"현재 체감온도는 {weather['feels_like']}°C입니다.",
        f"선택한 스타일은 {style}이며, 외출 목적은 {occasion}입니다."
    ]

    if weather["rain_probability"] >= 40:
        reasons.append("비가 내릴 가능성이 있어 우산을 추가했습니다.")

    if weather["wind_speed"] >= 20:
        reasons.append("바람이 강해 방풍 외투를 추천합니다.")

    # 체감온도에 따른 옷차림 사진 선택
    if temperature < 0:
        image = "images/winter.jpg"
    elif temperature < 7:
        image = "images/cold.jpg"
    elif temperature < 19:
        image = "images/spring.jpg"
    else:
        image = "images/summer.jpg"

    return {
        "top": top,
        "bottom": bottom,
        "outer": outer,
        "shoes": shoes,
        "extra": extra,
        "image": image,
        "style_message": style_messages[style],
        "occasion_message": occasion_messages[occasion],
        "reasons": reasons
    }
