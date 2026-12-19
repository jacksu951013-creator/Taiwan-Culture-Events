# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""


import requests
import json
import os

from database import create_database, save_event



# ==================================

# 文化部公開活動資料 API

# ==================================



API_URL = (

    "https://cloud.culture.tw/frontsite/trans/"

    "SearchShowAction.do?category=all&method=doFindTypeJ"

)



# ==================================

# 場館關鍵字

# ==================================



MUSEUM_KEYWORDS = [

    "博物館", "美術館", "科學館",

    "文化館", "文化中心", "歷史館",

    "天文館", "海洋館", "展覽館",

    "藝術館", "文學館", "紀念館",

    "科教館", "工藝館", "地方文化館",

    "故宮", "科博館", "科工館",

    "史前館", "台灣博物館"

]



# ==================================

# 資料格式轉換

# ==================================



def to_text(value):

    if value is None:

        return ""



    if isinstance(value, list):

        return "、".join(to_text(x) for x in value)



    if isinstance(value, dict):

        return str(value)



    return str(value)





# ==================================

# 取得活動資料

# ==================================



def get_events():

    print("正在連接文化部活動資料庫...")



    try:

        response = requests.get(

            API_URL,

            headers={"User-Agent": "Mozilla/5.0"},

            timeout=30

        )



        response.raise_for_status()

        data = response.json()



        if isinstance(data, dict):

            data = data.get("data", [])



        if not isinstance(data, list):

            print("API 資料格式錯誤")

            return []



        print("成功取得活動資料！")

        print("原始活動數量：", len(data))



        return data



    except Exception as e:

        print("資料取得失敗：", e)

        return []





# ==================================

# 判斷是否為館院活動

# ==================================



def is_museum_event(event):

    text = " ".join([

        to_text(event.get("showUnit")),

        to_text(event.get("masterUnit")),

        to_text(event.get("sourceWebName")),

        to_text(event.get("locationName")),

        to_text(event.get("location"))

    ])



    for keyword in MUSEUM_KEYWORDS:

        if keyword in text:

            return True



    return False





# ==================================

# 儲存活動

# ==================================



def save_events(data):

    count = 0
    export_data = []



    for event in data:



        if not is_museum_event(event):

            continue



        title = (

            to_text(event.get("title"))

            or to_text(event.get("titile"))

            or "未提供名稱"

        )



        museum = (

            to_text(event.get("masterUnit"))

            or to_text(event.get("showUnit"))

            or to_text(event.get("sourceWebName"))

            or "未提供場館"

        )



        description = to_text(

            event.get("descriptionFilterHtml")

        )



        start_date = to_text(

            event.get("startDate")

        )



        location = (

            to_text(event.get("locationName"))

            or to_text(event.get("location"))

            or "未提供地點"

        )



        url = (

            to_text(event.get("webSales"))

            or to_text(event.get("sourceWebPromote"))

            or ""

        )



        save_event(
            museum,
            title,
            description,
            start_date,
            location,
            url
        )

        export_data.append({
            "museum": museum,
            "title": title,
            "description": description,
            "date": start_date,
            "location": location,
            "url": url
        })

        count += 1

    # 輸出 JSON，提供網站讀取
    output_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "events.json"
    )

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            export_data,
            f,
            ensure_ascii=False,
            indent=2
        )

    print("活動資料已輸出至 events.json")



    print("成功儲存活動數量：", count)





# ==================================

# 主程式

# ==================================



def run_crawler():

    create_database()



    print("\n==============================")

    print("全台館院活動爬蟲開始執行")

    print("==============================\n")



    data = get_events()



    if data:

        save_events(data)

    else:

        print("目前沒有取得活動資料")



    print("\n==============================")

    print("爬蟲執行結束")

    print("==============================")





if __name__ == "__main__":

    run_crawler()
