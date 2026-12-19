# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import sqlite3
import os

DB_NAME = os.path.join(
    os.path.dirname(os.path.abspath(_file_)),
    "events.db"
)




# 建立資料庫

def create_database():



    conn = sqlite3.connect(DB_NAME)



    cursor = conn.cursor()



    cursor.execute("""

    CREATE TABLE IF NOT EXISTS events (



        id INTEGER PRIMARY KEY AUTOINCREMENT,



        museum TEXT,

        title TEXT,

        description TEXT,

        date TEXT,

        location TEXT,

        url TEXT UNIQUE



    )

    """)



    conn.commit()

    conn.close()





# 儲存活動

def save_event(museum, title, description,

               date, location, url):



    conn = sqlite3.connect(DB_NAME)



    cursor = conn.cursor()



    cursor.execute("""

    INSERT INTO events

    (museum, title, description, date, location, url)



    VALUES (?, ?, ?, ?, ?, ?)



    ON CONFLICT(url) DO UPDATE SET



    title = excluded.title,

    description = excluded.description,

    date = excluded.date,

    location = excluded.location

    """, (

        museum,

        title,

        description,

        date,

        location,

        url

    ))



    conn.commit()

    conn.close()





# 讀取活動

def get_events():



    conn = sqlite3.connect(DB_NAME)



    cursor = conn.cursor()



    cursor.execute("""

    SELECT * FROM events

    ORDER BY id DESC

    """)



    data = cursor.fetchall()



    conn.close()



    return data

