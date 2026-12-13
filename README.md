# ai-doc-assistant

ผู้ช่วยถามตอบจากเอกสาร (PDF, Word, TXT) ด้วย RAG และ AI agent ที่ค้นเอกสารและถามฐานข้อมูลยอดขายด้วย SQL
โปรเจกต์ฝึกเรียน AI Engineering ใช้ Gemini API

## ทำอะไรได้

- ถามคำถามจากเอกสารในโฟลเดอร์ `documents/` พร้อมบอกชื่อไฟล์ที่มา
- ตอบว่า "ไม่พบข้อมูลในเอกสาร" เมื่อไม่มีคำตอบ แทนการเดา
- Agent เลือกใช้เครื่องมือเอง: ค้นเอกสาร หรือรัน SQL (อ่านอย่างเดียว) กับฐานข้อมูลยอดขายตัวอย่าง
- วัดผลอัตโนมัติด้วยชุดคำถามทดสอบ

## วิธีทำงาน

เอกสาร → แบ่งท่อน → embeddings (แคชใน SQLite) → ค้นท่อนที่ใกล้คำถามที่สุด → ส่งให้ Gemini ตอบพร้อมที่มา

## ไฟล์สำคัญ

| ไฟล์ | หน้าที่ |
|---|---|
| `loader.py` | อ่าน PDF/DOCX/TXT และแบ่งท่อน |
| `cache.py` | เก็บ embeddings ไว้ ไม่ต้องสร้างซ้ำ |
| `rag.py` | ค้นหาและตอบจากเอกสาร |
| `setup_db.py` | สร้างฐานข้อมูลยอดขายตัวอย่าง (`shop.db`) |
| `sql_agent.py` | ให้ AI ถามฐานข้อมูลด้วย SQL |
| `agent.py` | รวมเครื่องมือค้นเอกสารและ SQL (อยู่ระหว่างทดสอบ) |
| `query.py` | รัน SQL เองเพื่อตรวจคำตอบของ AI |
| `eval.py`, `questions.csv` | วัดผลด้วยชุดคำถามพร้อมเฉลย |

ไฟล์ `main.py`, `chunk.py`, `search.py`, `summarize.py` เป็นแบบฝึกระหว่างเรียน

## ติดตั้ง

```bat
git clone https://github.com/Rawipol/ai-doc-assistant.git
cd ai-doc-assistant
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

สร้างไฟล์ `.env` แล้วใส่ API key จาก Google AI Studio

```
GEMINI_API_KEY=ใส่_key_ของคุณ
```

สร้างโฟลเดอร์ `documents/` แล้วใส่ไฟล์ PDF, DOCX หรือ TXT (โฟลเดอร์นี้ไม่ถูกเก็บใน repo)

## วิธีรัน

```bat
python rag.py
python setup_db.py
python agent.py
python eval.py
```

- `python rag.py` ถามตอบจากเอกสาร
- `python setup_db.py` สร้างฐานข้อมูลยอดขายตัวอย่าง (ทำครั้งเดียว)
- `python agent.py` agent ที่ใช้ทั้งเอกสารและ SQL
- `python eval.py` วัดผล

## ผลการวัดผล

รอบแรก: ผ่าน 13 ข้อ ไม่ผ่าน 0 ข้อ ที่เหลืออีก 17 ข้อยังวัดไม่ได้เพราะติดโควตา API ฟรี
(จะอัปเดตเมื่อวัดครบ 30 ข้อ)

## ข้อจำกัด

- โควตา free tier ของ Gemini จำกัดมาก (ต่อนาทีและต่อวัน)
- ภาษาไทยใน PDF บางไฟล์ดึงข้อความเพี้ยน และ PDF แบบสแกนยังไม่รองรับ
- ห้ามใช้กับข้อมูลลับ เพราะเนื้อหาถูกส่งไปที่ API

## แผนต่อไป

หน้าเว็บ, บันทึก log, นำขึ้นออนไลน์
