import random
import sqlite3
from datetime import date, timedelta

random.seed(42)  # ได้ข้อมูลชุดเดิมทุกครั้ง
menu = {"อเมริกาโน่เย็น": 55, "ลาเต้ร้อน": 60, "ชาไทยเมฆนุ่ม": 65, "โกโก้ปั่น": 75}

db = sqlite3.connect("shop.db")
db.execute("DROP TABLE IF EXISTS sales")
db.execute("CREATE TABLE sales (sale_date TEXT, item TEXT, quantity INTEGER, price INTEGER)")

day = date(2026, 11, 1)
while day <= date(2026, 11, 30):
    if day.weekday() != 2:  # ร้านปิดวันพุธ
        for item, price in menu.items():
            db.execute(
                "INSERT INTO sales VALUES (?, ?, ?, ?)",
                (day.isoformat(), item, random.randint(5, 30), price),
            )
    day += timedelta(days=1)

db.commit()
count = db.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
print("สร้างข้อมูลแล้ว", count, "แถว")
db.close()