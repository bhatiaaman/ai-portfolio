"""Ask — query the knowledge assistant with grounded, cited answers.

    python ask.py "what blockers recurred last quarter?"
"""
import os
import sys

from anthropic import Anthropic
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma

from ingest import EMB, DB_DIR

load_dotenv()
client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def ask(question: str, k: int = 4) -> str:
    db = Chroma(persist_directory=DB_DIR, embedding_function=EMB)
    hits = db.similarity_search(question, k=k)
    context = "\n\n".join(
        f"[{h.metadata.get('source', '?')}] {h.page_content}" for h in hits
    )
    prompt = (
        "Answer the question using ONLY the context below. "
        "Cite the source filename in [brackets] after each claim. "
        "If the context does not contain the answer, say "
        "'I don't have that in the provided documents.'\n\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )
    msg = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=800,
        messages=[{"role": "user", "content": prompt}],
    )
    return msg.content[0].text


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "what blockers recurred last quarter?"
    print(ask(q))
