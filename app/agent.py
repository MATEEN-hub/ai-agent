import os
import uuid
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_community.utilities import GoogleSerperAPIWrapper, WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun
from langgraph.prebuilt import create_react_agent

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

search = GoogleSerperAPIWrapper(serper_api_key=SERPER_API_KEY)
wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())


@tool
def web_search(query: str) -> str:
    """Search the web for current information, news and real-time facts."""
    return search.run(query)


@tool
def wikipedia_search(query: str) -> str:
    """Search Wikipedia for explanations about people, history, science and concepts."""
    return wikipedia.run(query)


@tool
def calculator(expression: str) -> str:
    """Do math calculations. Input must be a math expression like 2+2 or 100*0.15."""
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {str(e)}"


class AIAgent:
    def __init__(self):
        print("Loading AI Agent...")

        self.llm = ChatGroq(
            api_key=GROQ_API_KEY,
            model_name="llama3-8b-8192",
            temperature=0.7,
        )

        self.tools = [web_search, wikipedia_search, calculator]

        self.agent = create_react_agent(
            model=self.llm,
            tools=self.tools,
        )

        print("AI Agent ready!")

    def run(self, question: str) -> dict:
        try:
            result = self.agent.invoke(
                {"messages": [{"role": "user", "content": question}]}
            )
            answer = result["messages"][-1].content
            return {"answer": answer, "status": "success"}
        except Exception as e:
            return {"answer": f"Error: {str(e)}", "status": "error"}