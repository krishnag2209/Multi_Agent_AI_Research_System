from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
import os

from langchain_core.output_parsers import StrOutputParser
from tools import tavily_web_search, scrape_website
from dotenv import load_dotenv

load_dotenv()
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY_1"),
    model="openai/gpt-oss-20b",
    temperature=0,
    max_tokens=1024,
    reasoning_effort="low",
    timeout=60,
    max_retries=0
    # temperature=0,
    # max_tokens=1024,  # Note: LangChain uses 'max_tokens', not 'max_output_tokens'
)

llm2 = ChatGroq(
   api_key = os.getenv("GROQ_API_KEY_2"),
   model="openai/gpt-oss-20b",
    temperature=0,
    max_tokens=2048,
    reasoning_effort="low",
    timeout=60,
    max_retries=0
)
# 1st agent

def build_search_agent():
   agent1 = create_agent(
        model = llm2,
        tools = [tavily_web_search]
    )
   return agent1

# 2nd agent 
def build_reader_agent():
   agent2 = create_agent(
        model = llm2,
        tools = [scrape_website]
    )
   return agent2

# ChatPromptTemplate WRiter Chain
write_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structure and insightful report"),
    ("human", """ Write a detailed research report on the topic below.
    
    Topic: {topic}
    Research Gathered
    {research}
    
    Structure the report as:
    - Introduction
    - Key Findings (with 2-3 well-explained points)
    - Conclusion
    - Sources (list all URLs found in the research)
    
    Be detailed, factual and professional. """)
])

write_chain = write_prompt | llm | StrOutputParser()

#Critic Chain
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and construction research critic. Be honest and specific."),
    ("human", """ Review the research report below and evaluate it strictly.

    Report:
    {report}

    Respond in this exact format:

    Score : X/10 

    Strengths :
    - ...
    - ...

    Areas To improve:
    - ...
    - ...

    One line erdict:
    ...
    
    """)
])

critic_chain = critic_prompt | llm | StrOutputParser()
