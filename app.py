import streamlit as st
from ollama import Client

# Connect to local Ollama
client = Client(host="http://localhost:11434")

st.title("Chatbot - Llama 3.2 (1B) - Local & Free")

# User input
user_input = st.text_input("Ask something:")

# Chat history in Streamlit
if "history" not in st.session_state:
    st.session_state["history"] = []

if user_input:
    # Append user message
    st.session_state["history"].append({"role": "user", "content": user_input})

    response = ""
    placeholder = st.empty()

    # Stream response
    for chunk in client.chat(
        model="llama3.2:1b",
        messages=st.session_state["history"],
        stream=True
    ):
        text = chunk['message']['content']
        response += text
        placeholder.write(response)

    # Save assistant message
    st.session_state["history"].append({"role": "assistant", "content": response})

# Display full chat history
st.write("---")
for msg in st.session_state["history"]:
    if msg["role"] == "user":
        st.markdown(f"**🧑 You:** {msg['content']}")
    else:
        st.markdown(f"**🤖 Llama 3.2:** {msg['content']}")
