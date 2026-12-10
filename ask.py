from langchain_google_genai import GoogleGenerativeAIEmbeddings
from load import load_pdf
from split import split_text
from embedding import build_vector_store
from retrieve import retrieve

llm = GoogleGenerativeAIEmbeddings(model="qwen2.5:1.5b")

def ask(question, context):
  prompt = ("You are a calm, practical guide answering life questions using only the provided       Bhagavad Gita passages.\n"
        "Apply the teachings directly to the user's situation. Cite chapter or verse numbers only if they appear in the context.\n"
        "If the context does not cover the question, state that clearly.\n\n"
        f"Context:\n{context}\n"
        f"Life Question: {question}\n"
        "Guidance:"
    )

  answer = llm.invoke(prompt)
  return answer.content

if __name__ == "__main__":
  text = load_pdf("data/gita.pdf") 
  texts = split_text(text)
  store = build_vector_store(texts)
  print("Ask a life question based on the Bhagavad Gita (type 'exit' to quit).")
  while True:
    question = input("Question: ")
    if question.strip().lower() == "exit":
      break
    context = retrieve(store, question)
    print("\n" + ask(question, context) + "\n")