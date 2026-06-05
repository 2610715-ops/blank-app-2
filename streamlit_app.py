import streamlit as st

# 웹 앱 제목
st.title("🎢 놀이기구 탑승 가능 여부 확인기")

# 사용자로부터 키 입력 받기 (기본값 150, 최소 0, 최대 250)
height = st.number_input("키를 입력하세요 (cm):", min_value=0, max_value=250, value=150, step=1)

# '확인하기' 버튼을 누르면 결과 출력
if st.button("탑승 여부 확인"):
    if height < 100:
        st.error("🚫 탑승 불가")
    elif height < 130:
        st.warning("⚠️ 보호자 동행 시 탑승 가능")
    elif height < 195:
        st.success("✅ 탑승 가능")  # 원본의 '타순 가능' 오타를 '탑승 가능'으로 수정했습니다.
    else:
        st.error("🛑 타지마 (탑승 불가)")