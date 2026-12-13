import sqlite3

db = sqlite3.connect("file:shop.db?mode=ro", uri=True)  # อ่านอย่างเดียว
while True:
    q = input("\nSQL (exit เพื่อออก): ").strip()
    if q.lower() == "exit":
        break
    try:
        cur = db.execute(q)
        print([c[0] for c in cur.description])
        for row in cur.fetchmany(20):
            print(row)
    except Exception as e:
        print("error:", e)