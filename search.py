import math
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()


def embed(text):
    result = client.models.embed_content(model="gemini-embedding-2", contents=text)
    return result.embeddings[0].values


def similarity(a, b):  # cosine similarity ยิ่งมากยิ่งใกล้กัน
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


with open("docs.txt", encoding="utf-8-sig") as f:
    text = f.read()
chunks = ["## " + p.strip() for p in text.split("\n## ")[1:]]

print("กำลังสร้าง embeddings...")
vectors = [embed(f"title: none | text: {c}") for c in chunks]  # ส่งทีละท่อน
print("พร้อมแล้ว", len(vectors), "ท่อน")

while True:
    question = input("\nค้นหา (exit เพื่อออก): ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    q = embed(f"task: search result | query: {question}")
    scores = [(similarity(q, v), c) for v, c in zip(vectors, chunks)]
    scores.sort(reverse=True)

    for score, chunk in scores[:3]:  # 3 อันดับแรก
        print(f"{score:.3f}  {chunk.splitlines()[0]}")