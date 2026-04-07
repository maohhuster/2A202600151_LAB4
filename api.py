from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn
from langgraph.checkpoint.memory import MemorySaver

import sys
import os

# Add 'src' directory to the front of sys.path so that both 'tools' and 'agent'
# modules resolve correctly when uvicorn runs from the project root.
SRC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
sys.path.insert(0, SRC_DIR)

# Now import 'agent' directly (not 'src.agent') because 'src' is on the path
from agent import builder

# Compile the graph with memory so it remembers the conversation natively
memory = MemorySaver()
graph = builder.compile(checkpointer=memory)

app = FastAPI(title="TravelBuddy API")

class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default_thread"

@app.post("/chat")
async def chat_endpoint(req: ChatRequest):
    config = {"configurable": {"thread_id": req.thread_id}}
    
    # Generate the response via the LangGraph graph
    result = graph.invoke({"messages": [("human", req.message)]}, config=config)
    
    # Get the latest message (from the AI)
    final_message = result["messages"][-1]
    
    return {"reply": final_message.content}

# Serve the frontend
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
