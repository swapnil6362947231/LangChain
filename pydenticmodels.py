from pydantic import BaseModel, Field
from langchain_ollama import ChatOllama

# Define output structure
class Student(BaseModel):
    name: str = Field(description="Student name")
    age: int = Field(description="Student age")
    skills: list[str] = Field(description="Student skills")

# Load model
llm = ChatOllama(model="gemma3:1b")

# Create structured output model
structured_llm = llm.with_structured_output(Student)

# Ask question
response = structured_llm.invoke(
    "My name is Swapnil. I am 23 years old. "
    "I know Python, Java and LangChain."
)

print(response)
print(response.name)
print(response.skills)