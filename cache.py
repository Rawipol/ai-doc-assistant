import hashlib
import json
import sqlite3


def get_vectors(chunks, embed):
    db = sqlite3.connect("embeddings.db")
    db.execute("CREATE TABLE IF NOT EXISTS cache (id TEXT PRIMARY KEY, vector TEXT)")
    vectors, new = [], 0

    for chunk in chunks:
        key = hashlib.sha256(chunk.encode("utf-8")).hexdigest()  # ลายนิ้วมือของข้อความ
        row = db.execute("SELECT vector FROM cache WHERE id = ?", (key,)).fetchone()
        if row:
            vector = json.loads(row[0])
        else:
            vector = embed(f"title: none | text: {chunk}")
            with db:  # บันทึกทันที
                db.execute("INSERT OR REPLACE INTO cache VALUES (?, ?)", (key, json.dumps(vector)))
            new += 1
        vectors.append(vector)

    db.close()
    print(f"สร้างใหม่ {new} ท่อน ใช้ของเดิม {len(chunks) - new} ท่อน")
    return vectors