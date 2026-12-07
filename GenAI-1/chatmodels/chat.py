from langchain.chat_models import init_chat_model

llm = init_chat_model(
    model = "qwen2.5:1.5b",
    model_provider = "ollama",
    max_tokens =20,
    temperature = 0.5
)


response = llm.invoke([{"role": "user", "content":"What is AI?"}])
print(response.text)