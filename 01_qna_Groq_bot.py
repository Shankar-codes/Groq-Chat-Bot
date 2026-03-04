from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
import streamlit as st

llm = ChatGroq(model="qwen/qwen3-32b")

st.title("Building the chatbot")
st.markdown("Building the chatbot with GroqAI")

st.write("Ask me anything about GroqAI and I'll do my best to answer!")

if "message" not in st.session_state:
    st.session_state.message = []
    
for msg in st.session_state.message:
    role = msg["role"]
    content = msg["content"]
    st.chat_message(role).markdown(content)
    
#this align the in botton to the page
query = st.chat_input("Start your chat:")
if query:
    st.session_state.message.append({"role": "user", "content": query})
    st.chat_message("user").markdown(query)
    llm_response = llm.invoke(query)
    st.chat_message("assistant").markdown(llm_response.content)
    st.session_state.message.append({"role": "assistant", "content": llm_response.content})

# while True:
#     query = input("Enter your question: ")
#     if query.lower() in ["exit", "quit", "bye"]:
#         print("Goodbye!")
#         break
#     res = llm.invoke(query)
#     print("Shankar Agent:", res.content)