from typing import Dict , TypedDict , List
from langgraph.graph import StateGraph

class stateof(TypedDict):
    name: str
    values: list
    operation: int
    result: str 

def node(state: stateof) -> stateof:
    """ this is node will add and multiply """
    if state['operation'] == "+":
        state['result']= sum(state['values'])
    else :
        
        state['result']= p  
    

    return state


graph=StateGraph(stateof)
graph.add_node("add_mul", node)
graph.set_entry_point("add_mul")
graph.set_finish_point("add_mul")
app = graph.compile()

resultof=app.invoke({"name":"edwin", "values":[1,2,3], "operation":"*"})
print(resultof["result"])