from langchain_classic.tools.retriever import create_retriever_tool
from langchain_tavily import TavilySearch

from vectorstore import retriever

# RAG Tool
rag_tool = create_retriever_tool(
    retriever,
    name="search_knowledge_base",
    description="""
    Search the stored PDF documents.

    Use this tool when the user asks about:
    - PDF content
    - Company policies
    - Internal documentation
    - Information contained in uploaded files
    """
)

# Tavily Tool
web_tool = TavilySearch(
    max_results=3,
    topic="general",
    search_depth="basic",
    include_answer=False,
    include_raw_content=False,
)