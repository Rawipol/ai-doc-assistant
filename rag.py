import math
from dotenv import load_dotenv
from google import genai
from google.genai import types
from loader import load_chunks
from cache import get_vectors

load_dotenv()
client = genai.Client()

SYSTEM_PROMPT = """
คุณเป็นผู้ช่วยตอบคำถามจากเอกสาร
- ตอบจาก "ข้อมูลอ้างอิง" ที่ให้มาเท่านั้น ห้ามใช้ความรู้อื่น
- ถ้าข้อมูลอ้างอิงไม่มีคำตอบ ให้ตอบว่า "ไม่พบข้อมูลในเอกสาร"
- ท้ายคำตอบให้ระบุชื่อไฟล์และตำแหน่งจากข้อความ [ที่มา: ...]
- ตอบเป็นภาษาไทย กระชับ
"""


def embed(text):
    result = client.models.embed_content(model="gemini-embedding-2", contents=text)
    return result.embeddings[0].values


def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


def search(question, chunks, vectors, top_k=3):
    q = embed(f"task: question answering | query: {question}")
    scores = [(similarity(q, v), c) for v, c in zip(vectors, chunks)]
    scores.sort(reverse=True)
    return [chunk for _, chunk in scores[:top_k]]


def answer(question, found):
    context = "\n\n".join(found)
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=f"ข้อมูลอ้างอิง:\n{context}\n\nคำถาม: {question}",
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )
    return response.text

chunks = load_chunks()

print("กำลังเตรียมเอกสาร...")
vectors = get_vectors(chunks, embed)

if __name__ == "__main__":
    while True:
        question = input("\nคุณ: ").strip()
        if question.lower() == "exit":
            break
        if not question:
            continue
        try:
            found = search(question, chunks, vectors)
            print("AI:", answer(question, found))
            print("(ค้นเจอ:", ", ".join(c.splitlines()[0] for c in found), ")")
        except Exception as e:
            print("เกิดข้อผิดพลาด:", e)