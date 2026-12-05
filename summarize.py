from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()
client = genai.Client(http_options=types.HttpOptions(timeout=120_000))


class Summary(BaseModel):  # รูปแบบคำตอบที่ต้องการ
    title: str
    summary: str
    key_points: list[str]


with open("sample.txt", encoding="utf-8-sig") as f:
    text = f.read()

print(f"อ่านไฟล์แล้ว {len(text)} ตัวอักษร กำลังส่งให้ AI...")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=f"สรุปเอกสารต่อไปนี้เป็นภาษาไทย:\n\n{text}",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=Summary,
    ),
)

print("ได้คำตอบแล้ว")

result = response.parsed  # ได้เป็น object ของ Python

print("หัวข้อ:", result.title)
print("สรุป:", result.summary)
for point in result.key_points:
    print("-", point)

with open("summary.json", "w", encoding="utf-8") as f:
    f.write(result.model_dump_json(indent=2))