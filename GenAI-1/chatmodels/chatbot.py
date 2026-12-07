from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
llm = init_chat_model(
    model = "llama3.2:1b ",
    model_provider = "ollama",
    max_tokens =20,
    temperature = 0.5
)

print("Choose your AI mode")
print("Press 1 for Angry mode")
print("Press 2 for funny mode")
print("Press 3 for sad mode")

choice = int(input("Enter your choice: "))

if choice == 1:
    mode = "You are Angry AI agent. Respond agressively"
elif choice == 2:
    mode = "You are Funny AI agent. Respond with Jokes"
elif choice == 3:
    mode = "You are Sad AI agent. respond impatiently"
messages = [
    SystemMessage(content = mode)
]
print("Welcome: ")
while True:
    prompt = input("You: ")
    messages.append(HumanMessage(content = prompt))
    if prompt in ("exit", "break", "end"):
        break

    response = llm.invoke(messages)
    messages.append(AIMessage(content = response.text))
    print("Bot: ", response.text)

print(messages)   