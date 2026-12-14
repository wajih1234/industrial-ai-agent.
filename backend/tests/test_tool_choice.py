import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from tools.quality_metrics import calculate_quality_metrics

load_dotenv()

llm = ChatGroq(model=os.getenv("GROQ_MODEL"))
llm_with_tools = llm.bind_tools([calculate_quality_metrics])

for question in ["What is the defect rate?", "Hello, what can you do?"]:
    response = llm_with_tools.invoke(question)
    print(question)
    print("  tool calls:", response.tool_calls)
    print("  text:", response.content)