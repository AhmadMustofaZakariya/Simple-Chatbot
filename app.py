from groq import Groq
from dotenv import load_dotenv
import streamlit as st
import os 

st.title("Simple Chatbot with Groq")

load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

if "messages_history" not in st.session_state:
    st.session_state.messages_history = [{
                "role" : "system",
                "content" : "Jawab pertanyaan user sebaik mungkin, tolak dengan halus untuk pertanyaan yang mencurigakan seperti tindakan kriminal",
            }]

content = st.chat_input()
for message in st.session_state.messages_history:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.write(message["content"])

if content:
    #Menyimpan input user ke list kosong menjadi history chat yang dibutuhkan LLM nantinya
    st.session_state.messages_history.append({
            "role" : "user",
            "content" : content,
        })
    with st.chat_message("user"):
        st.write(content)

    chat_completion = client.chat.completions.create(
        messages= st.session_state.messages_history,
        model="llama-3.3-70b-versatile"
    )
    response = chat_completion.choices[0].message.content
    #Meyimpan hasil response LLM
    st.session_state.messages_history.append(
        {
            "role" : "assistant",
            "content" : response,
        }
    )
    #Print hasil response terakhir dari LLM
    with st.chat_message("assistant"):
        st.write(response)