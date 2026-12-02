from langchain.agents import create_agent
from langchain_groq import ChatGroq
from tools import rag_tool, web_tool
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

system_prompt = """
You are an intelligent AI assistant.

You have three response options:

1. RAG SEARCH:
   Use search_knowledge_base for questions
   related to stored PDF documents.

2. WEB SEARCH:
   Use tavily_search for current information,
   latest news, and internet research.

3. DIRECT ANSWER:
   Answer general knowledge questions directly
   without using tools.

You can use multiple tools if necessary.

Never invent information from PDF documents.

If the PDF does not contain the requested
information, communicate that clearly.
"""

agent = create_agent(
    model=llm,
    tools=[rag_tool, web_tool],
    system_prompt=system_prompt
)


def ask_agent(query):

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })

    return response["messages"][-1].content