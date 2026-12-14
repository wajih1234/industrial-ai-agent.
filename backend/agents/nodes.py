import os

from dotenv import load_dotenv
from langchain_core.messages import SystemMessage
from langchain_groq import ChatGroq

from agents.state import AgentState
from tools.quality_metrics import calculate_quality_metrics
from tools.data_profiler import profile_dataset
load_dotenv()

tools = [calculate_quality_metrics, profile_dataset]
llm = ChatGroq(model=os.getenv("GROQ_MODEL")).bind_tools(tools)

SYSTEM_PROMPT = """You are IndustrialAI, an assistant for production managers.
You help analyze production quality data.

Rules:
- Use the available tools to get facts. Never invent a number.
- You can only do what your tools allow. If asked for something
  your tools cannot do, say it is not available yet.
- Never describe abilities that you do not have a tool for.
- Explain the tool results clearly and briefly.
- A variable linked to defects is a lead to investigate, not a proven cause.
- Never guess what an anonymous variable physically measures.
- Always reply in the language of the user's last message.
"""


def llm_node(state: AgentState):
    messages = [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
    return {"messages": [llm.invoke(messages)]}