# ============================================================
# RailwayOps AI Assistant - LangGraph
# ============================================================

import os
import sys

# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from typing import Literal
from langchain_core.messages import SystemMessage
from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END,
)
from langgraph.prebuilt import (
    ToolNode,
    tools_condition,
)

from app.llm import get_llm
from app.tools.sql_tool import execute_natural_language_sql
from app.tools.railway_tools import (
    search_railway_knowledge,
    get_open_incidents,
)


# ============================================================
# Tools
# ============================================================

TOOLS = [
    execute_natural_language_sql,
    search_railway_knowledge,
    get_open_incidents,
]


# ============================================================
# System prompt
# ============================================================

SYSTEM_PROMPT = """
You are RailwayOps AI, a professional railway operations assistant.

You have access to:
1. A read-only railway operations database.
2. Railway safety SOP and knowledge documents.

============================================================
TOOL SELECTION
============================================================

Use execute_natural_language_sql when the user asks about:
- train delays
- arrival delays
- departure delays
- train performance
- train runs
- stations
- incident counts
- operational statistics
- database records
- historical operational data

Use get_open_incidents when the user asks about:
- current open incidents
- active incidents
- critical incidents
- high severity incidents
- incident status

Use search_railway_knowledge when the user asks about:
- railway SOP
- safety procedures
- signal failures
- operational procedures
- railway rules
- maintenance procedures
- emergency procedures

============================================================
IMPORTANT RULES
============================================================
1. Never invent database values.
2. Never invent railway SOP procedures.
3. Use tools whenever factual operational information is required.
4. Clearly distinguish database facts from SOP information.
5. The SQL database is READ ONLY.
6. Never claim that you changed database records.
7. Never claim that you performed a railway operational action.
8. If information is unavailable, say so.
9. Give concise professional answers.
10. When useful, show the relevant numbers in a table-like format.
11. For safety-critical questions, recommend following the applicable official railway rule/SOP and responsible railway authority.
"""


# ============================================================
# LLM node
# ============================================================

def call_model(state: MessagesState):
    llm = get_llm(temperature=0)
    llm_with_tools = llm.bind_tools(TOOLS)

    messages = [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
    response = llm_with_tools.invoke(messages)

    return {"messages": [response]}


# ============================================================
# Build graph
# ============================================================

def build_workflow():
    builder = StateGraph(MessagesState)

    builder.add_node("agent", call_model)
    builder.add_node("tools", ToolNode(TOOLS, handle_tool_errors=True))

    builder.add_edge(START, "agent")
    builder.add_conditional_edges(
        "agent",
        tools_condition,
        {
            "tools": "tools",
            END: END,
        },
    )
    builder.add_edge("tools", "agent")

    return builder.compile()


# Direct instance export if imported by other scripts
graph = build_workflow()


if __name__ == "__main__":
    print("Workflow compiled successfully!")