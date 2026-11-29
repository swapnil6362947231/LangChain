
import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

st.title("Prompt Template Chatbot")

# User role
role = st.selectbox(
    "Select Your role:",
    ["AI Engineer", "Data Scientist",
     "Data Engineer", "Data Analyst"]
)

# User inputs
goal = st.text_input("What Goal You Have in Mind?")
context = st.text_area("Tell Me About Your Experience")

# Create Prompt Template
template = PromptTemplate(
    template="""You are a senior {AI_role} working
in a company.

Your goal is {AI_goal}.

The user's experience is {AI_context}.

Give helpful guidance based on the user's role,
goal and experience.""",
    input_variables=["AI_role", "AI_goal", "AI_context"]
)

# Load Gemma model
llm = OllamaLLM(model="gemma3:1b")

# Button
if st.button("Answer"):

    if goal and context:

        # Generate prompt
        prompt = template.invoke({
            "AI_role": role,
            "AI_goal": goal,
            "AI_context": context
        })

        # Get LLM response
        with st.spinner("Generating response..."):
            response = llm.invoke(prompt)

        st.subheader("AI Response")
        st.write(response)

    else:
        st.warning("Please enter your goal and experience.")
