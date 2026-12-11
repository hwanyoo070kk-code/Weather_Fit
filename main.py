
import streamlit as st

from datetime import datetime
from zoneinfo import ZoneInfo

from weather import get_weather
from recommendation import recommend_outfit
from wardrobe import load_wardrobe, add_item, delete_item
from history import load_history, save_history, delete_history, clear_history


# Weather Fit 디자인 설정

st.markdown("""
<style>
    .stApp {
        background-color: #F4F9FF;
    }

    h1, h2, h3 {
        color: #24476B;
    }

    div.stButton > button {
        background-color: #4A90E2;
        color: white;
        border-radius: 12px;
        border: none;
        padding: 10px 20px;
        font-weight: bold;
        transition: 0.2s;
    }

    div.stButton > button:hover {
        background-color: #286BB5;
        color: white;
        border: none;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 15px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }

    div[data-testid="stExpander"] {
        background-color: white;
        border-radius: 12px;
    }

    div[data-testid="stForm"] {
        background-color: white;
        padding: 15px;
        border-radius: 15px;
    }
</style>
""", unsafe_allow_html=True)


# 화면 설정
st.set_page_config(
    page_title="Weather Fit",
    page_icon="🌤️",
    layout="wide"
)


st.title("🌤️ Weather Fit")


# 현재 날짜 및 실시간 시계
@st.fragment(run_every="1s")
def show_clock():
    now = datetime.now(ZoneInfo("Asia/Seoul"))

    weekdays = ["월", "화", "수", "목", "금", "토", "일"]

    date_text = now.strftime("%Y년 %m월 %d일")
    weekday = weekdays[now.weekday()]
    time_text = now.strftime("%H:%M:%S")

    col1, col2 = st.columns(2)

    col1.metric("📅 오늘의 날짜", f"{date_text} ({weekday})")
    col2.metric("🕒 현재 시간", time_text)

show_clock()


st.markdown("""
### 오늘 날씨에 가장 잘 어울리는 옷차림은?
날씨와 나의 취향을 분석해 매일 새로운 코디를 추천합니다.
""")

st.divider()


st.write(
    "오늘의 날씨를 확인하고 나에게 어울리는 옷차림을 추천받아 보세요."
)

st.divider()


# 사용자 설정
st.header("👤 나의 옷차림 설정")

col1, col2 = st.columns(2)

with col1:
    city = st.text_input("지역을 입력하세요", "청주시")

    cold_sensitivity = st.selectbox(
        "추위를 얼마나 타나요?",
        ["추위를 많이 탐", "보통", "더위를 많이 탐"]
    )

with col2:
    style = st.selectbox(
        "선호하는 패션 스타일",
        ["캐주얼", "스트릿", "댄디", "스포티"]
    )

    occasion = st.selectbox(
        "오늘의 외출 목적",
        ["학교", "데이트", "운동", "일상", "면접"]
    )


st.divider()


# 날씨 확인 및 옷차림 추천
if st.button("🌤️ 날씨 확인하고 옷 추천받기", use_container_width=True):

    with st.spinner("날씨를 분석하고 옷차림을 추천하고 있습니다..."):

        try:
            # 날씨 정보 가져오기
            weather = get_weather(city)

            # 옷차림 추천 실행
            outfit = recommend_outfit(
                weather,
                cold_sensitivity,
                style,
                occasion
            )

            st.success(f"{weather['city']}의 날씨 분석이 완료되었습니다!")

            # 현재 날씨
            st.header("🌈 현재 날씨")

            st.title(
                f"{weather['temperature']}°C"
            )

            st.write(
                f"현재 날씨: **{weather['description']}**"
            )

            # 상세 날씨
            st.subheader("📊 날씨 상세 정보")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "체감온도",
                f"{weather['feels_like']}°C"
            )

            col2.metric(
                "습도",
                f"{weather['humidity']}%"
            )

            col3.metric(
                "풍속",
                f"{weather['wind_speed']} km/h"
            )

            col4.metric(
                "강수확률",
                f"{weather['rain_probability']}%"
            )

            st.divider()

            # 옷차림 추천 결과
            st.header("👕 AI 옷차림 추천")

            # 추천 옷차림 이미지
            st.subheader("📸 오늘의 추천 코디")

            try:
                st.image(
                    outfit["image"],
                    caption="오늘의 날씨에 어울리는 추천 코디",
                    use_container_width=True
                )
            except Exception:
                st.warning("옷차림 이미지를 불러올 수 없습니다.")


            st.write(
                "현재 날씨와 사용자의 설정을 분석한 추천 결과입니다."
            )

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("상의")
                st.info(outfit["top"])

                st.subheader("하의")
                st.info(outfit["bottom"])

                st.subheader("외투")
                st.info(outfit["outer"])

            with col2:
                st.subheader("신발")
                st.info(outfit["shoes"])

                st.subheader("추가 준비물")

                if outfit["extra"]:
                    for item in outfit["extra"]:
                        st.write(f"• {item}")
                else:
                    st.write("추가 준비물은 없습니다.")

            st.divider()
            
            # 옷장에 등록된 옷과 추천 결과 연결
            st.divider()
            st.header("🧥 내 옷장에서 활용하기")

            wardrobe_items = load_wardrobe()

            categories = {
                "상의": outfit["top"],
                "하의": outfit["bottom"],
                "외투": outfit["outer"],
                "신발": outfit["shoes"]
            }

            if wardrobe_items:
                for category, recommendation in categories.items():
                    my_items = [
                        item["name"]
                        for item in wardrobe_items
                        if item["category"] == category
                    ]

                    st.subheader(category)

                    if my_items:
                        st.write(
                            f"추천 옷차림: {recommendation}"
                        )
                        st.success(
                            "내 옷장 활용 가능: "
                            + ", ".join(my_items)
                        )
                    else:
                        st.write(
                            f"추천 옷차림: {recommendation}"
                        )
                        st.caption(
                            "해당 종류의 등록된 옷이 없습니다."
                        )
            else:
                st.info(
                    "옷장에 옷을 등록하면 가지고 있는 옷을 "
                    "활용한 코디를 확인할 수 있습니다."
                )

            # 스타일 및 외출 목적
            st.header("✨ 스타일 분석")

            st.write(outfit["style_message"])
            st.write(outfit["occasion_message"])

            st.subheader("💡 AI 추천 이유")

            for reason in outfit["reasons"]:
                st.write(f"• {reason}")

            st.success(
                "Weather Fit의 옷차림 추천이 완료되었습니다!"
            )

            # 추천 결과 저장
            if st.button("💾 오늘의 코디 저장하기"):
                save_history(weather, outfit)
                st.success("추천 결과가 저장되었습니다!")


        except Exception as e:
            st.error(f"오류가 발생했습니다: {e}")


# 나만의 옷장
st.divider()
st.header("👔 나만의 옷장")

st.write("내가 가지고 있는 옷을 등록해 보세요.")

with st.form("wardrobe_form"):
    category = st.selectbox(
        "옷 종류",
        ["상의", "하의", "외투", "신발"]
    )

    item_name = st.text_input(
        "옷 이름",
        placeholder="예: 검은색 니트"
    )

    submitted = st.form_submit_button("옷장에 등록하기")

    if submitted:
        if item_name.strip():
            add_item(category, item_name.strip())
            st.success("옷장에 등록되었습니다!")
            st.rerun()
        else:
            st.warning("옷 이름을 입력해 주세요.")

# 등록된 옷 표시
wardrobe_items = load_wardrobe()

if wardrobe_items:
    for i, item in enumerate(wardrobe_items):
        col1, col2, col3 = st.columns([2, 5, 1])

        col1.write(item["category"])
        col2.write(item["name"])

        if col3.button("삭제", key=f"delete_{i}"):
            delete_item(i)
            st.rerun()
else:
    st.info("아직 등록된 옷이 없습니다.")

st.caption(
    "Weather Fit | 날씨 데이터를 활용한 AI 의류 추천 서비스"
)


# 추천 기록 페이지
st.divider()
st.header("📚 나의 추천 기록")

st.write("이전에 저장했던 날씨와 코디 추천 결과를 확인할 수 있습니다.")

history = load_history()

if history:
    for i, record in enumerate(history):

        with st.expander(
            f"📅 {record['date']} | {record['city']} | {record['temperature']}°C"
        ):
            st.write(f"날씨: {record['description']}")
            st.write(f"체감온도: {record['feels_like']}°C")

            st.subheader("👕 저장된 코디")
            st.write(f"상의: {record['top']}")
            st.write(f"하의: {record['bottom']}")
            st.write(f"외투: {record['outer']}")
            st.write(f"신발: {record['shoes']}")

            st.write(
                "추가 준비물: "
                + (", ".join(record["extra"]) if record["extra"] else "없음")
            )

            if st.button("기록 삭제", key=f"history_delete_{i}"):
                delete_history(i)
                st.rerun()

    if st.button("🗑️ 모든 추천 기록 삭제"):
        clear_history()
        st.rerun()

else:
    st.info("아직 저장된 추천 기록이 없습니다.")
