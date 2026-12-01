from langchain_core.runnables import RunnableConfig

from app.libs.thought_stream import thought_handler
from app.libs.types import GraphState


def init_session(state: GraphState, config: RunnableConfig) -> GraphState:
    sid = state.get("session_id") or config.get("configurable", {}).get("thread_id")
    if sid:
        thought_handler.register_session(sid)
    return {
        "session_id": sid,
        "model": state.get("model") or "global.amazon.nova-2-lite-v1:0",
        "region": state.get("region") or "us-east-1",
    }
