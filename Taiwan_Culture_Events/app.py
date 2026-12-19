# -*- coding: utf-8 -*-



import streamlit as st

import pandas as pd

import json

import os



# 網站設定

st.set_page_config(

    page_title="全台館院活動平台",

    page_icon="🏛️",

    layout="wide"

)



# 網站標題

st.title("🏛️ Taiwan Culture Events")



st.subheader("全台博物館與文化場館活動整合平台")



st.write(

    "探索全台各地博物館、美術館及文化場館的最新活動。"

)



st.divider()



# 讀取 JSON 資料

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "events.json")



if os.path.exists(DATA_FILE):



    with open(DATA_FILE, "r", encoding="utf-8") as f:

        events = json.load(f)



else:

    events = []



# 顯示活動

if events:



    df = pd.DataFrame(events)



    df = df.rename(columns={

        "museum": "場館",

        "title": "活動名稱",

        "description": "活動介紹",

        "date": "活動日期",

        "location": "地點",

        "url": "活動網址"

    })



    # 活動統計

    col1, col2 = st.columns(2)



    col1.metric(

        "活動總數",

        len(df)

    )



    col2.metric(

        "場館數量",

        df["場館"].nunique()

    )



    st.divider()



    # 搜尋功能

    st.header("🔍 活動搜尋")



    keyword = st.text_input(

        "輸入活動名稱或關鍵字"

    )



    museum = st.selectbox(

        "選擇場館",

        ["全部"] + sorted(df["場館"].dropna().unique().tolist())

    )



    result = df.copy()



    if keyword:



        result = result[

            result["活動名稱"].str.contains(

                keyword,

                case=False,

                na=False

            )

        ]



    if museum != "全部":



        result = result[

            result["場館"] == museum

        ]



    st.divider()



    st.header("📌 活動列表")



    if len(result) == 0:

        st.info("找不到符合條件的活動。")



    for _, row in result.iterrows():



        with st.container(border=True):



            st.subheader(row["活動名稱"])



            st.write("場館：", row["場館"])



            st.write("日期：", row["活動日期"])



            st.write("地點：", row["地點"])



            st.write("活動介紹：", row["活動介紹"])



            if row["活動網址"]:

                st.link_button(

                    "前往官方活動頁面",

                    row["活動網址"]

                )



else:



    st.info("目前尚無活動資料，請稍後再試。")
