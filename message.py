from langchain_ollama import ChatOllama
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,AIMessage
)

model = ChatOllama(model="gemma3:1b")

messages = [
    SystemMessage(content="You are a Python teacher."),
    HumanMessage(content="Explain Python in simple words."),
     AIMessage(
    content="LangChain is a framework for developing LLM applications."
)
]

response = model.invoke(messages)

print(response.content)