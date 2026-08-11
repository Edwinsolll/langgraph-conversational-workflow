import os
from typing import Dict , TypedDict , List , Union
from langgraph.graph import StateGraph , START , END
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

class stateof(TypedDict):
    message:list[Union[AIMessage,HumanMessage]]

llm = ChatGroq(
    model="qwen/qwen3.6-27b",
    api_key=os.environ.get("GROQ_API_KEY"),
            reasoning_format="hidden")

def process(state:stateof)->stateof:
    """ this will gives the response using llm"""

    response=llm.invoke(state["message"])
    state["message"].append(AIMessage(content=response.content))

    print(f"\nAI: {response.content}")
    #print("current state", state["message"])
    return state

graph=StateGraph(stateof)
graph.add_node("node1",process)
graph.add_edge(START,"node1")
graph.add_edge("node1",END)
agent=graph.compile()

convo_history=[]

userinput=input("enter")

while userinput!= "exit":
    convo_history.append(HumanMessage(content=userinput))
    result=agent.invoke({"message":convo_history})
    convo_history=result["message"]
    userinput=input("enter")

with open("logging.txt", "w", encoding="utf-8") as file:
    file.write("Your Conversation Log:\n")
    
    for message in convo_history:
        if isinstance(message, HumanMessage):
            file.write(f"You: {message.content}\n")
        elif isinstance(message, AIMessage):
            file.write(f"AI: {message.content}\n\n")
    file.write("End of Conversation")

print("Conversation saved to logging.txt")