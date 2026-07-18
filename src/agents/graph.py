from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from typing import TypedDict, Annotated
import operator

from src.config import GROQ_API_KEY, LLM_MODEL
from src.tools.resume_retriever import resume_retriever
from src.tools.candidate_summary import candidate_summary
from src.tools.skill_matcher import skill_matcher
from src.tools.experience_calculator import experience_calculator
from langchain_core.messages import HumanMessage, SystemMessage



# ── State ──────────────────────────────────────────────
class AgentState(TypedDict):
    messages: Annotated[list, operator.add]


# ── Tools ──────────────────────────────────────────────
tools = [resume_retriever, candidate_summary, skill_matcher, experience_calculator]

# ── LLM with tools bound ───────────────────────────────
llm = ChatGroq(api_key=GROQ_API_KEY, model=LLM_MODEL)
llm_with_tools = llm.bind_tools(tools)


# ── Nodes ──────────────────────────────────────────────

SYSTEM_MESSAGE = SystemMessage(content="""
You are an expert HR assistant analyzing a candidate's resume.
You have access to tools to retrieve information from the resume.
Always use the available tools to find information before answering.
Give clean, direct answers only. 
Do not mention tools, calculations, or your reasoning process in the answer.
If you cannot find the information, say "This information is not available in the resume."
""")


def agent_node(state: AgentState) -> AgentState:
    messages = [SYSTEM_MESSAGE] + state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

def should_continue(state: AgentState) -> str:
    last_message = state["messages"][-1]
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return END


# ── Graph ──────────────────────────────────────────────
def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("agent", agent_node)
    graph.add_node("tools", ToolNode(tools))

    graph.set_entry_point("agent")

    graph.add_conditional_edges(
        "agent",
        should_continue,
        {"tools": "tools", END: END}
    )

    graph.add_edge("tools", "agent")

    return graph.compile()


def run_agent(question: str) -> str:
    graph = build_graph()
    result = graph.invoke({
        "messages": [HumanMessage(content=question)]
    })
    return result["messages"][-1].content