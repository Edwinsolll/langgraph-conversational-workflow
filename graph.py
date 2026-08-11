from typing import Dict , TypedDict
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    message: str

def graphnode(state: AgentState)->AgentState:
    """ this node is appriatiation node it will appreiate the user """

    state["message"]="hi " + state["message"] + " i appriatiate you for being like this "

    return state

graph=StateGraph(AgentState)
graph.add_node("greeter",graphnode)
graph.set_entry_point("greeter")
graph.set_finish_point("greeter")
app = graph.compile()

result=app.invoke({"message":"bob"})
print(result)
