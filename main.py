from openai import OpenAI 
import streamlit as st

api_key = st.secrets["OPENAI_API_KEY"]

llm = OpenAI(
  base_url="https://generativelanguage.googleapis.com/v1beta/", 
  api_key=api_key)

st.write("## ChatPQP 🤖")

if "msg_list" not in st.session_state:
    st.session_state["msg_list"] = []

for msg in st.session_state["msg_list"]:
    st.chat_message(msg["role"]).write(msg["content"])

user_msg = st.chat_input("Digite sua mensagem...")

if user_msg:
    st.chat_message("user").write(user_msg)
    st.session_state["msg_list"].append({"role": "user", "content": user_msg})
    
    with st.spinner("Pensando..."):
        try:
            ai_response = llm.chat.completions.create(
                messages=st.session_state["msg_list"], 
                model="gemini-3.5-flash"
            )
            
            ai_response_txt = ai_response.choices[0].message.content
            
            st.chat_message("assistant").write(ai_response_txt)
            st.session_state["msg_list"].append({"role": "assistant", "content": ai_response_txt})           
        except Exception as e:
            st.error(e)

if not st.session_state["msg_list"]:
    st.info("Envie uma mensagem abaixo para começar!")