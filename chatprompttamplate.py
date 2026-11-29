from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

# Create chat template
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful {role}."),
    ("human", "Explain {topic} in simple words.")
])

# Create model
model = ChatOllama(model="gemma3:1b")

# Generate prompt
prompt = chat_template.invoke({
    "role": "Python teacher",
    "topic": "LangChain"
})

# Get response
response = model.invoke(prompt)

print(response.content)