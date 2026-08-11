from typing import Annotated , Sequence, TypedDict
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage,ToolMessage,BaseMessage
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph,END

load_dotenv()

document=""

class main(TypedDict):
    message:Annotated[Sequence[BaseMessage], add_messages]

    
