import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()


def get_tavily_client():
    """Get and return Tavily client instance."""
    
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not found in environment variables")
    
    return TavilyClient(api_key=api_key)


def search_tavily(query: str, max_results: int = 2) -> list:
    """Search the web using Tavily API and return clean content."""
    
    try:
        tavily = get_tavily_client()
        response = tavily.search(query=query, max_results=max_results)
        
        results = []
        for result in response.get("results", []):
            results.append(result['content'])
        
        return results
    
    except Exception as e:
        print(f"Error during web search: {e}")
        return []


def search_web(query: str, max_results: int = 5) -> list:
    """Search the web using Tavily API (alias for search_tavily)."""
    return search_tavily(query, max_results)
