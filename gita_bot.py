import os
from dotenv import load_dotenv
from google import genai
import chromadb

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

db = chromadb.PersistentClient(path="./chroma_db")
collection = db.get_collection("bhagavad_gita")


def ask_gita(question):
    results = collection.query(query_texts=[question], n_results=5)
    passages = results["documents"][0]
    metadatas = results["metadatas"][0]

    context = ""
    pages = []
    for i in range(len(passages)):
        page = metadatas[i]["page"]
        context += f"[Page {page}]: {passages[i]}\n\n"
        pages.append(page)

    prompt = f"""Answer the question using ONLY these Bhagavad Gita passages. Mention the page numbers.

Passages:
{context}

Question: {question}
"""
    response = client.models.generate_content(model="gemini-3.5-flash", contents=prompt)
    return response.text, sorted(set(pages))


if __name__ == "__main__":
    print("Bhagavad Gita Bot! Type 'quit' to exit.\n")

    while True:
        question = input("Ask your question: ").strip()
        if question.lower() in ["quit", "exit"]:
            break
        if question == "":
            continue

        answer, pages = ask_gita(question)
        print("\n" + answer)
        print(f"\n(Pages: {pages})\n")
