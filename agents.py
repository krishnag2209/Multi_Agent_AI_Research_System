from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate

from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.output_parsers import strOutputParser
from tools import web_search, scrape_website, scrape_url
from dotenv import load_dotenv

load_dotenv()



