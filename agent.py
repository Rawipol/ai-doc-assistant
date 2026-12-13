import sqlite3
from dotenv import load_dotenv
from google import genai
from google.genai import types
from rag import search, chunks, vectors  # ระบบค้นเอกสารที่ทำไว้แล้ว

load_dotenv()
client = genai.Client()

SYSTEM_PROMPT = """
คุณเป็นผู้ช่วยของร้านกาแฟเมฆน้อย มีเครื่องมือ 2 อย่าง
1) search_docs: ค้นเอกสารของร้าน (คู่มือพนักงาน เมนูและโปรโมชัน บันทึกโปรเจกต์)
   ใช้กับคำถามเรื่องกฎ สวัสดิการ ราคาตามเมนู และข้อมูลทั่วไป
2) run_sql: ถามฐานข้อมูลยอดขาย ตารางชื่อ sales
   คอลัมน์ sale_date (YYYY-MM-DD), item, quantity (จำนวนแก้ว), price (บาทต่อแก้ว)
   มีข้อมูลเฉพาะเดือนพฤศจิกายน 2026 ใช้กับคำถามเรื่องตัวเลขยอดขาย

กติกา
- เลือกเครื่องมือให้ตรงกับคำถาม ถ้าคำถามต้องใช้ทั้งสองอย่าง ให้ใช้ทั้งสอง
- ตอบจากผลของเครื่องมือเท่านั้น ห้ามเดา ถ้าไม่พบข้อมูลให้ตอบว่า "ไม่พบข้อมูล"
- รายได้ = quantity * price
- ใช้เครื่องมือให้น้อยที่สุด เขียน SQL เพียง 1 คำสั่งถ้าทำได้
- ตอบเป็นภาษาไทย กระชับ และบอกว่าข้อมูลมาจากเอกสารไฟล์ไหนหรือจากฐานข้อมูลยอดขาย
"""


def search_docs(question: str) -> str:
    """Search the coffee shop's documents (staff handbook, menu and promotions, project notes).

    Args:
        question: What to look for, written in Thai.
    """
    print("   [ค้นเอกสาร]", question)
    found = search(question, chunks, vectors)
    return "\n\n".join(found)


def run_sql(query: str) -> str:
    """Run a read-only SQL SELECT query on the shop sales database and return the rows.

    Args:
        query: A single SQLite SELECT statement.
    """
    print("   [SQL]", query)
    if not query.strip().lower().startswith("select"):
        return "Error: only SELECT queries are allowed."

    db = None
    try:
        db = sqlite3.connect("file:shop.db?mode=ro", uri=True)
        cursor = db.execute(query)
        columns = [c[0] for c in cursor.description]
        rows = cursor.fetchmany(50)
        return str({"columns": columns, "rows": rows})
    except Exception as e:
        print("   [ERROR]", e)
        return f"Error: {e}"
    finally:
        if db:
            db.close()


config = types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT,
    tools=[search_docs, run_sql],
)
chat = client.chats.create(model="gemini-3.5-flash", config=config)  # ใช้ชื่อรุ่นเดียวกับที่ใช้อยู่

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