from pypdf import PdfReader
import chromadb

print("Reading The Bhagavad Gita.pdf...")
reader = PdfReader("The Bhagavad Gita.pdf")

chunks = []
page_numbers = []
ids = []

count = 0
for page_num, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    text = " ".join(text.split())

    if len(text) < 50:
        continue

    for start in range(0, len(text), 800):
        chunk = text[start : start + 1000]
        chunks.append(chunk)
        page_numbers.append({"page": page_num})
        ids.append(f"id_{count}")
        count = count + 1

print(f"Created {len(chunks)} chunks.")

db = chromadb.PersistentClient(path="./chroma_db")
if "bhagavad_gita" in [c.name for c in db.list_collections()]:
    db.delete_collection("bhagavad_gita")
collection = db.create_collection("bhagavad_gita")

for i in range(0, len(chunks), 100):
    collection.add(
        documents=chunks[i : i + 100],
        metadatas=page_numbers[i : i + 100],
        ids=ids[i : i + 100],
    )
    print(f"Saved {i + len(chunks[i : i + 100])} / {len(chunks)} chunks")

print("Done! Database is ready.")
