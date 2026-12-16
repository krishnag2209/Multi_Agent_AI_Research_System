from langchain.tools import tool
import requests

from tavily import TavilyClient
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import os
from rich import print

load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILT_API_KEY"))

# web search tool using Tavily API
@tool
def web_search(query: str) -> str:
    """
    Search the web for recent and reliable 
    information on a topic. Return the title and URL
    """
    results = tavily_client.search(query=query, max_results=2)

    fetch_data = []

    for fetch in results["results"]:
        fetch_data.append(f"Title : {fetch['title']}\nURL : {fetch['url']}\nSnippet: {fetch['content'][:200]}")

    return "\n\n".join(fetch_data)


# Using Beautiful soap 
@tool
def scrape_website(url: str) -> str:
    """
    Extract useful textual content from a webpage.
    Use this tool to collect detailed information
    from websites, articles, and research pages.
    """
    try:
        headers = {
           # "User-Agent": "Mozilla/5.0"
        "User-Agent": "ResearchAgent/1.0",
        "Accept": "text/html",
        "Accept-Language": "en-US,en;q=0.9"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=8
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unnecessary HTML elements
        for tag in soup([
            "script", "style", "nav", "footer",
            "header", "aside", "iframe", "noscript"
        ]):
            tag.decompose()

        # Extract page title
        title = soup.title.get_text(strip=True) if soup.title else "Unknown"

        # Extract main content
        main = soup.find("article") or soup.find("main") or soup.body or soup

        text = main.get_text(separator="\n", strip=True)

        # Remove empty lines
        clean_text = "\n".join(
            line.strip()
            for line in text.splitlines()
            if line.strip()
        )

        return (
            f"Title: {title}\n"
            f"Source: {url}\n\n"
            f"Content:\n{clean_text[:200]}"
        )

    except requests.exceptions.Timeout:
        return f"Error: Request timed out for {url}"

    except requests.exceptions.RequestException as e:
        return f"Error scraping website: {str(e)}"


print(scrape_website.invoke("https://sports.ndtv.com/cricket/news"))