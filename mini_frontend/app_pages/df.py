import streamlit as st
import pandas as pd

st.title("Dataframe")

df = pd.DataFrame(
    {
        "name": ["Kim", "Lee", "Park", "Choi"],  # 이 줄은 예제의 핵심 동작을 단계별로 보여주기 위한 코드입니다.
        "score": [70, 88, 95, 82],  # 이 줄은 예제의 핵심 동작을 단계별로 보여주기 위한 코드입니다.
        "study_time": [2.0, 3.5, 4.0, 3.0],  # 이 줄은 예제의 핵심 동작을 단계별로 보여주기 위한 코드입니다.
    }
)

st.dataframe(df)

# 평균점수
avg_score = df["score"].mean()

# 최고점 학생
max_index = df["score"].idxmax()
max_name = df.loc[max_index, "name"]
max_score = df.loc[max_index, "score"]

# 최저점 학생
min_index = df["score"].idxmin()
min_name = df.loc[min_index, "name"]
min_score = df.loc[min_index, "score"]

# 컬럼 3개 생성
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("평균 점수", f"{avg_score:.1f}점")

with col2:
    st.metric("최고점", f"{max_name} ({max_score}점)")

with col3:
    st.metric("최저점", f"{min_name} ({min_score}점)")