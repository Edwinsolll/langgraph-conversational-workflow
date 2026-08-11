from typing import Dict,TypedDict, List
from langgraph.graph import StateGraph, START , END

class stateof(TypedDict):
    no1:int
    no2:int
    operation1:str
    no3:int
    no4:int
    operation2:str
    output:int
    output2:int

def router(state:stateof)->stateof:
    """ this decides which node to select"""
    if state['operation1'] == "+":
        return 'additional_edge1'   
    elif state['operation1']=="-":
        return 'sub_edge1'

def addnode(state:stateof)->stateof:
    """ thiw will add two numbers"""
    state['output']=state["no1"] + state["no2"]
    return state


def subnode(state:stateof)->stateof:
    """ this will minus"""
    state['output']=state["no1"] - state["no2"]
    return state


def router2(state:stateof)->stateof:
    """ this decides which node to select"""
    if state['operation2'] == "+":
        return 'additional_edge2'   
    elif state['operation2']=="-":
        return 'sub_edge2'


def addnode2(state:stateof)->stateof:
    """ thiw will add two numbers"""
    state['output2']=state["no3"] + state["no4"]
    return state

def subnode2(state:stateof)->stateof:
    """ thiw will sub two numbers"""
    state['output2']=state["no3"] - state["no4"]
    return state

graph=StateGraph(stateof)
graph.add_node("adds",addnode)
graph.add_node("subs",subnode)
graph.add_node("router1", lambda state:state)
graph.add_edge(START,"router1")
graph.add_conditional_edges(
    "router1",
    router,

    {       
        "additional_edge1":"adds",
        "sub_edge1":"subs"
    }

)


graph.add_node("router", lambda state:state)
graph.add_node("subs2",subnode2)
graph.add_node("adds2",addnode2)
graph.add_edge("adds", "router")
graph.add_edge("subs", "router")
graph.add_edge("adds2", END)
graph.add_edge("subs2", END)



graph.add_conditional_edges(
    "router",
    router2,

    {       
        "additional_edge2":"adds2",
        "sub_edge2":"subs2"
    }

)
app=graph.compile()
result=app.invoke({"no1":4,"no2":5,"operation1":"+","no3":2,"no4":9,"operation2":"-"})
print(result)
