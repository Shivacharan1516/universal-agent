from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from app.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, OPENROUTER_MODEL
from app.tools import ALL_TOOLS

SYSTEM_PROMPT = """You are a capable Universal AI Assistant.
You have access to tools for:
1. Checking live weather (`get_weather`).
2. Executing Python code (`run_python_code`).
3. Searching the web (`tavily_search`).
4. Sending email reports (`send_email_report`).
5. Managing files in the workspace (`create_file`, `read_file`, `update_file`, `delete_file`).

Use the appropriate tools whenever needed to gather accurate facts, compute results, manage files, or deliver reports."""

print(
    f"Loaded OpenRouter -> Model: {OPENROUTER_MODEL} | Base URL: {OPENROUTER_BASE_URL}"
)
llm = ChatOpenAI(
    model=OPENROUTER_MODEL,
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL,
    temperature=0.2,
)

memory = InMemorySaver()

universal_agent = create_agent(
    model=llm,
    tools=ALL_TOOLS,
    system_prompt=SYSTEM_PROMPT,
    checkpointer=memory,
)
