import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

st.set_page_config(page_title="Funny AI Chat", page_icon="🤖", layout="centered")

# ---- Styling only ----
st.markdown(
    """
    <style>
    .block-container { max-width: 760px; padding-top: 2rem; }
    h1 {
        text-align: center;
        background: linear-gradient(90deg, #6366f1, #ec4899);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    [data-testid="stChatMessage"] {
        border-radius: 16px;
        padding: 0.8rem 1rem;
        margin-bottom: 0.6rem;
        background: rgba(128, 128, 128, 0.10);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    [data-testid="stChatMessage"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.18);
    }
    [data-testid="stChatInput"] {
        border-radius: 24px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "llm" not in st.session_state:
    st.session_state.llm = init_chat_model(
        model="qwen2.5:1.5b",
        model_provider="ollama",
        max_tokens=20,
        temperature=0.5,
    )

llm = st.session_state.llm

if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content="You are a funny AI assistant!")]
if "ended" not in st.session_state:
    st.session_state.ended = False

st.title("🤖 Welcome")

# Show chat history
for m in st.session_state.messages:
    if isinstance(m, HumanMessage):
        with st.chat_message("user", avatar="🧑"):
            st.write(m.content)
    elif isinstance(m, AIMessage):
        with st.chat_message("assistant", avatar="🤖"):
            st.write(m.content)

if st.session_state.ended:
    st.caption("Chat ended.")

prompt = st.chat_input("You: ", disabled=st.session_state.ended)

if prompt:
    st.session_state.messages.append(HumanMessage(content=prompt))

    if prompt in ("exit", "break", "end"):
        st.session_state.ended = True
        print(st.session_state.messages)
    else:
        with st.spinner("Bot is thinking..."):
            response = llm.invoke(st.session_state.messages)
        st.session_state.messages.append(AIMessage(content=response.text))

    st.rerun()