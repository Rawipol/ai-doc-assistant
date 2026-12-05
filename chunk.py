with open("docs.txt", encoding="utf-8-sig") as f:
    text = f.read()

# ตัดตรงหัวข้อที่ขึ้นต้นด้วย ##
parts = text.split("\n## ")
chunks = ["## " + p.strip() for p in parts[1:]]

print("จำนวนท่อน:", len(chunks))
for i, chunk in enumerate(chunks, start=1):
    print(f"\n--- ท่อนที่ {i} ({len(chunk)} ตัวอักษร) ---")
    print(chunk.splitlines()[0])