from typing import Annotated, Literal
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from tools import search_flights, search_hotels, calculate_budget
from dotenv import load_dotenv


load_dotenv()

with open("system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

tools_list = [search_flights, search_hotels, calculate_budget]
llm = ChatOpenAI(model = "gpt-4o", temperature = 0.2)
llm_with_tools = llm.bind_tools(tools_list)

def agent_node(state: AgentState):
    messages = state["messages"]
    if not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages

    response = llm_with_tools.invoke(messages)

    if response.tool_calls:
        for tc in response.tool_calls:
            print(f"-> Gọi công cụ: {tc['name']}({tc['args']})")
    else:
        print("-> Trả lời trực tiếp")

    return {"messages": [response]}


builder = StateGraph(AgentState)
builder.add_node("agent", agent_node)

tool_node = ToolNode(tools_list)
builder.add_node("tools", tool_node)

# Add Edge
'''
def tools_condition(state: AgentState) -> Literal["END" , "tools"]:
    if state.get("Finish", False):
        return "tools"
    else:
        return END
'''

builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")
#builder.add_edge(END, "Ending")
graph = builder.compile()
# visualization
# from IPython.display import Image, display
# try:
#     display(Image(graph.get_graph().draw_mermaid_png()))
# except Exception:
#     pass

if __name__ == "__main__":
    print("TravelBuddy - TRỢ LÝ DU LỊCH")
    print("Gõ quit để thoát")
    print("-"*80)
    while True:
        user_input = input("\nBạn: ").strip()
        if user_input.lower() in ("quit", "exit"):
            break

        print("TravelBuddy đang suy nghĩ...")
        result = graph.invoke({"messages": [("human", user_input)]})
        final = result["messages"][-1]
        print(f"\nTravelBuddy: {final.content}")
