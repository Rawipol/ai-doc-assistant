from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()
chat = client.chats.create(model="gemini-3.5-flash")

print("Please exit to out of question")
while True:
    question = input("QUESTION: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    try:
        response = chat.send_message(question)
        print("AI:", response.text)
    except Exception as e:
        print("เกิดข้อผิดพลาด:", e)