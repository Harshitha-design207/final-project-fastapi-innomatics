from langgraph.graph import StateGraph
from utils import get_response

class State(dict):
    pass

def process_node(state):
    query = state.get("query", "")

    answer, docs = get_response(query)

    print("\n💬 Answer:\n")
    print(answer if answer else "No response available")

    return state
    # 🔥 FORCE answer into state properly
    state.update({"answer": answer})

    return state


def output_node(state):
    answer = state.get("answer")

    if answer:
        print("\n💬 Answer:\n")
        print(answer)
    else:
        print("\n💬 Answer:\n No response available")

    return state


def build_graph():
    graph = StateGraph(State)

    graph.add_node("process", process_node)

    graph.set_entry_point("process")

    return graph.compile()
