import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# Set your OpenAI API Key
os.environ["OPENAI_API_KEY"] = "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"

# Initialize model
llm = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0.9
)

# Prompt
text = "You are Indian Stocks Market Analyzer: Top 5 likely to continue momentum"

# Invoke model
response = llm.invoke([HumanMessage(content=text)])

# Print response
print(response.content)