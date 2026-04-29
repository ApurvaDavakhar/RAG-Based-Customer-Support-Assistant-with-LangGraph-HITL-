from langgraph.graph import StateGraph

class GraphState(dict):
    pass

def process_query(state):
    query = state["query"]

    if "refund" in query.lower():
        state["route"] = "billing"

    else:
        state["route"] = "general"

    return state

workflow = StateGraph(GraphState)

workflow.add_node("process", process_query)

workflow.set_entry_point("process")

app = workflow.compile()