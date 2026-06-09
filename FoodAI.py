import os

os.environ['OPENAI_API_KEY'] = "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"
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
llm = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0.9
)
text = "What are 5 vacation destinations for someone who likes to eat pasta?"
response = llm.invoke([HumanMessage(content=text)])
print(response.content)

