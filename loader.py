from pathlib import Path
from docx import Document
from pypdf import PdfReader


def read_file(path):  # คืนรายการ (ตำแหน่ง, ข้อความ)
    ext = path.suffix.lower()
    if ext == ".pdf":
        pages = PdfReader(path).pages
        return [(f"หน้า {i}", p.extract_text() or "") for i, p in enumerate(pages, start=1)]
    if ext == ".docx":
        doc = Document(path)
        lines = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                lines.append(" | ".join(cell.text for cell in row.cells))
        return [("ทั้งไฟล์", "\n".join(lines))]
    if ext == ".txt":
        return [("ทั้งไฟล์", path.read_text(encoding="utf-8-sig"))]
    return []


def split_text(text, size=800, overlap=150):  # ตัดตามความยาว ให้ซ้อนกันเล็กน้อย
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]


def load_chunks(folder="documents"):
    chunks = []
    for path in sorted(Path(folder).glob("*")):
        if path.name.startswith("~$"):  # ไฟล์ชั่วคราวของ Word
            continue
        for where, text in read_file(path):
            if text.strip():
                for piece in split_text(text.strip()):
                    chunks.append(f"[ที่มา: {path.name}, {where}]\n{piece}")
    return chunks


if __name__ == "__main__":
    chunks = load_chunks()
    print("จำนวนท่อน:", len(chunks))
    for c in chunks:
        print("\n---\n" + c[:200])