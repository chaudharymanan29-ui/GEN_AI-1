from langchain_ollama import OllamaEmbeddings

model = OllamaEmbeddings(
    model = "nomic-embed-text:latest",
)

texts = [
    "Hi how are you?",
    "Whats your name?"
]

vector = model.embed_documents(texts)

print(vector)