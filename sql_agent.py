import sqlite3
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

SYSTEM_PROMPT = """
คุณเป็นผู้ช่วยวิเคราะห์ยอดขายของร้านกาแฟ
ฐานข้อมูล SQLite มีตารางเดียวชื่อ sales:
  sale_date TEXT    (รูปแบบ YYYY-MM-DD)
  item      TEXT    (ชื่อเมนู)
  quantity  INTEGER (จำนวนแก้วที่ขายได้ในวันนั้น)
  price     INTEGER (ราคาต่อแก้ว หน่วยบาท)
ข้อมูลมีเฉพาะเดือนพฤศจิกายน 2026 และร้านปิดวันพุธ
- ต้องใช้เครื่องมือ run_sql หาตัวเลขเสมอ ห้ามเดา
- รายได้ = quantity * price
- ตอบเป็นภาษาไทย กระชับ และบอกตัวเลขที่ได้จากข้อมูล
- ถ้าข้อมูลไม่พอตอบ ให้บอกตรง ๆ
- เขียน SQL ให้น้อยที่สุด ถ้าทำได้ให้ใช้เพียง 1 คำสั่งต่อคำถาม
"""


def run_sql(query: str) -> str:
    """Run a read-only SQL SELECT query on the shop database and return the rows.

    Args:
        query: A single SQLite SELECT statement.
    """
    print("   [SQL]", query)  # ดูได้ว่า AI สั่งอะไร
    if not query.strip().lower().startswith("select"):
        return "Error: only SELECT queries are allowed."

    db = None
    try:
        db = sqlite3.connect("file:shop.db?mode=ro", uri=True)  # เปิดแบบอ่านอย่างเดียว
        cursor = db.execute(query)
        columns = [c[0] for c in cursor.description]
        rows = cursor.fetchmany(50)  # จำกัดไม่เกิน 50 แถว
        return str({"columns": columns, "rows": rows})
    except Exception as e:
        print("   [ERROR]", e)
        return f"Error: {e}"
    finally:
        if db:
            db.close()


config = types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT,
    tools=[run_sql],  # ส่งฟังก์ชันให้ AI ใช้ได้
)
chat = client.chats.create(model="gemini-3.5-flash", config=config)
print("พิมพ์ exit เพื่อออก")
while True:
    question = input("\nคุณ: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue
    try:
        response = chat.send_message(question)
        print("AI:", response.text)
    except Exception as e:
        print("เกิดข้อผิดพลาด:", e)