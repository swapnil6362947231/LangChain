
import streamlit as st
from langchain_ollama import OllamaLLM

st.title("Google Gemma Chatbot")

# Load Gemma model
llm = OllamaLLM(model="gemma3:1b")

# User input
prompt = st.text_input("Enter your question:")

if st.button("Submit"):
    if prompt:
        with st.spinner("Generating response..."):
            response = llm.invoke(prompt)

        st.write("### Response:")
        st.write(response)
