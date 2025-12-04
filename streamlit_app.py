import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import koreanize_matplotlib  # 한글 폰트 자동 설정

# 구글 시트에서 데이터 불러오기
sheet_url = "https://docs.google.com/spreadsheets/d/1vRFHx5wiaN71AbzEzv7dZKfqR8I398fXyxsr_YwqyyQ/gviz/tq?tqx=out:csv"
df = pd.read_csv(sheet_url)

st.title("🎈 숩숩이의 데이터 시각화")
st.write("안녕하세요! 통계시간입니다. 다양한 그래프를 통해 데이터를 분석해봅시다 😊")

st.subheader("1. 원본 데이터 미리보기")
st.dataframe(df)

st.subheader("2. 기초 통계량 확인")
st.write(df.describe())

# 수치형/범주형 변수 목록
num_columns = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
cat_columns = df.select_dtypes(include='object').columns.tolist()

# 히스토그램
st.subheader("3. 히스토그램")
selected_col = st.selectbox("히스토그램으로 보고 싶은 열을 선택하세요", num_columns)
fig1, ax1 = plt.subplots()
sns.histplot(df[selected_col], kde=True, ax=ax1)
st.pyplot(fig1)

# 상자그림
st.subheader("4. 상자그림(Boxplot)")

selected_col2 = st.selectbox("값으로 사용할 수치형 변수", num_columns, key="box")
group_col = st.selectbox("그룹을 나눌 범주형 변수 (선택)", ["없음"] + cat_columns)

fig2, ax2 = plt.subplots()

if group_col != "없음":
    sns.boxplot(x=df[group_col], y=df[selected_col2], ax=ax2)
    ax2.set_xlabel(group_col)
else:
    sns.boxplot(y=df[selected_col2], ax=ax2)

st.pyplot(fig2)
