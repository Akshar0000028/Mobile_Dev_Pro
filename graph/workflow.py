from langgraph.graph import StateGraph, END
from graph.state import AgentState
from graph.nodes import *
from graph.router import route_agent


def router_node(state):
    return state


def build_graph():
    g = StateGraph(AgentState)

    g.add_node("router", router_node)
    g.add_node("kotlin", run_kotlin)
    g.add_node("swift", run_swift)
    g.add_node("react_native", run_react_native)
    g.add_node("flutter", run_flutter)
    g.add_node("codegen", run_codegen)
    g.add_node("validator", validate_output)

    g.set_entry_point("router")

    g.add_conditional_edges("router", route_agent, {
        "kotlin": "kotlin",
        "swift": "swift",
        "react_native": "react_native",
        "flutter": "flutter",
        "codegen": "codegen",
    })

    for node in ["kotlin", "swift", "react_native", "flutter"]:
        g.add_edge(node, "validator")

    def validation_router(s):
        retries = s.get("retries", 0)
        if s["validation"] == "PASS":
            return END
        if retries >= 2:
            return END
        s["retries"] = retries + 1
        return "router"

    g.add_conditional_edges(
        "validator",
        validation_router,
        {
            END: END,
            "router": "router"
        }
    )

    return g.compile()
