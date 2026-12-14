import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model=os.getenv("GROQ_MODEL"))
response = llm.invoke("Say hello in one short sentence.")
print(response.content)