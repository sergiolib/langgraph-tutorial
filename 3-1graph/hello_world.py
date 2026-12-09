import typing
from asyncio import SafeChildWatcher

from langgraph.graph import StateGraph


class AgentState(typing.TypedDict):
    message: str


def greeting_node(state: AgentState) -> AgentState:
    """Simple node that adds a greeting message to the state"""

    state["message"] = "Hey " + state["message"] + ", how is your day going?"

    return state


graph = StateGraph(AgentState)

graph.add_node("greeter", greeting_node)
# Set the start node
graph.set_entry_point("greeter")
# Set the end node
graph.set_finish_point("greeter")

app = graph.compile()
