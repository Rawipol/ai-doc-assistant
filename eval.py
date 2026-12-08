import csv
import re
import time
from rag import search, answer, chunks, vectors

def with_retry(fn, *args, tries=4, wait=30):
    for n in range(tries):
        try:
            return fn(*args)
        except Exception as e:
            if n == tries - 1:
                raise
            print(f"   ลองใหม่ใน {wait} วินาที ({str(e)[:60]})")
            time.sleep(wait)

with open("questions.csv", encoding="utf-8-sig") as f:
    tests = list(csv.DictReader(f))

results = []
for i, t in enumerate(tests, start=1):
    try:
        found = with_retry(search, t["question"], chunks, vectors)
        reply = with_retry(answer, t["question"], found)
        body = re.sub(r"\[ที่มา.*?\]", "", reply)  # ไม่นับตัวเลขในส่วนที่มา
        status = "ผ่าน" if all(k.strip().lower() in body.lower() for k in t["keyword"].split(";")) else "ไม่ผ่าน"
    except Exception as e:
        reply, status = str(e), "error"
    print(i, status, t["question"])
    results.append({**t, "status": status, "reply": reply})
    time.sleep(20)  # เว้นช่วง ลดโอกาสเกินโควตา

passed = sum(r["status"] == "ผ่าน" for r in results)
print(f"\nคะแนน: {passed}/{len(results)}")

with open("eval_results.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["question", "keyword", "status", "reply"])
    writer.writeheader()
    writer.writerows(results)