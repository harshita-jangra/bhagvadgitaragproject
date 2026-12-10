from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv
import os

def build_vector_store(chunks):
  embeddings = GoogleGenerativeAIEmbeddings(model="nomic-embed-text")
  vector_store = InMemoryVectorStore.from_texts(
    texts = [chunk.page_content for chunk in chunks],
    embedding=embeddings,
  )
  return vector_store

if __name__ == "__main__":
  chunks = split_text(load_pdf("data/gita.pdf"))
  store = build_vector_store(chunks)
  print(store)  