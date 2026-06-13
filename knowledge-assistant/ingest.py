"""Ingest — build the local vector store from docs/ (run once).

    python ingest.py

Fill in the EMB embedding model for your provider (see README).
"""
from langchain_community.document_loaders import DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma

# TODO: choose an embedding model, e.g.:
#   from langchain_openai import OpenAIEmbeddings; EMB = OpenAIEmbeddings()
#   or a local/HF embedding model from the DeepLearning.AI course.
EMB = None  # <-- set this

DB_DIR = "./db"


def build():
    if EMB is None:
        raise SystemExit("Set EMB (embedding model) first — see README.")
    docs = DirectoryLoader("docs/").load()
    if not docs:
        raise SystemExit("Add some .txt/.pdf files to docs/ first.")
    chunks = RecursiveCharacterTextSplitter(
        chunk_size=800, chunk_overlap=100
    ).split_documents(docs)
    Chroma.from_documents(chunks, embedding=EMB, persist_directory=DB_DIR)
    print(f"Indexed {len(chunks)} chunks into {DB_DIR}")


if __name__ == "__main__":
    build()
