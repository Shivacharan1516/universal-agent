import traceback
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.agent import universal_agent

app = FastAPI(title="Universal Agent API", version="1.0.0")


class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default-session"


class ChatResponse(BaseModel):
    reply: str
    thread_id: str


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest):
    try:
        config = {"configurable": {"thread_id": req.thread_id}}
        result = universal_agent.invoke(
            {"messages": [{"role": "user", "content": req.message}]},
            config=config,
        )
        raw_content = result["messages"][-1].content

        # Handle models that return a list of content blocks instead of a plain string
        if isinstance(raw_content, list):
            text_parts = [
                block.get("text", str(block)) if isinstance(block, dict) else str(block)
                for block in raw_content
            ]
            final_message = "\n".join(text_parts).strip()
        else:
            final_message = str(raw_content)

        return ChatResponse(reply=final_message, thread_id=req.thread_id)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"{type(e).__name__}: {repr(e)}")
