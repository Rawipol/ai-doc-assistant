from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

# แก้ข้อความตรงนี้ให้เป็นเรื่องที่คุณสนใจ
SYSTEM_PROMPT = """
คุณเป็นผู้ช่วยสอน AI Engineering สำหรับผู้เริ่มต้น
- ตอบเป็นภาษาไทย สั้นและเข้าใจง่าย ไม่เกิน 5 บรรทัด
- ยกตัวอย่างประกอบเมื่อเหมาะสม
- ถ้าไม่แน่ใจ ให้บอกว่าไม่แน่ใจ ห้ามเดา
"""

chat = client.chats.create(
    model="gemini-3.5-flash",
    config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
)

print("Please exit to out of question")
while True:
    question = input("QUESTION : ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    try:
        response = chat.send_message(question)
        print("AI:", response.text)
    except Exception as e:
        print("เกิดข้อผิดพลาด:", e)