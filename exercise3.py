from typing import Dict , TypedDict , List
from langgraph.graph import StateGraph

class stateis(TypedDict):
    name : str
    age: int 
    skills : list
    result:any

def node1(state: stateis)-> stateis:
    """ this node will say the name and greet """

    state['result']=f"hi {state['name']}  nice to you "
    return state

def node2(state: stateis)-> stateis:
    """ this node will say the age of urs """

    state['result']=f"{state['result']} {state['age']}  old ur are  "
    return state

def node3(state: stateis)-> stateis:
    """ this node will list the skills of user """

    state['result']=state['result']+ f"{" ".join(state['skills'])} ur are good at these "
    return state

graph = StateGraph(stateis)
graph.add_node("nameteller",node1)
graph.add_node("ageteller",node2)
graph.add_node("skillslisting",node3)
graph.set_entry_point("nameteller")
graph.set_finish_point("skillslisting")
graph.add_edge("nameteller","ageteller")
graph.add_edge("ageteller","skillslisting")
app=graph.compile()

final= app.invoke({"name":"edwin", "age":"12", "skills":["coding ","drawing ","meditation"]})
print(final)



