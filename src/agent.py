from src.memory import (
    save_message,
    get_conversation_history
)

from src.tool_registry import TOOLS


def run_agent(user_input,
              retriever_function,
              vector_store,
              llm):

    history = get_conversation_history()

    router_prompt = f"""
You are an AI agent.

Conversation History:
{history}

Your task is to decide
which tool should handle
the user request.

Available tools:

1. search
- use for answering questions
from documents

2. summarize
- use for summarizing documents

3. help
- use for help or capabilities questions

Reply ONLY with:
search
or
summarize
or
help

User input:
{user_input}
"""

    tool_name = llm.invoke(
        router_prompt
    ).content.strip().lower()

    print(f"\n[Selected Tool]: {tool_name}")

    tool_function = TOOLS.get(tool_name)

    if tool_function is None:

        return "No suitable tool found."

    if tool_name == "search":
        
        save_message(
        "user",
        user_input
    )

    response = tool_function(
    user_input,
    retriever_function,
    vector_store,
    llm
    )

    save_message(
    "assistant",
    response
    )

    return response