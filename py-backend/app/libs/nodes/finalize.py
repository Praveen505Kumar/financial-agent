from langchain_core.messages import AIMessage

from app.libs.types import GraphState


def finalize(state: GraphState) -> GraphState:
    answer = state.get("answer")
    if not answer:
        return {}
    return {"messages": [*state.get("messages", []), AIMessage(content=answer)]}
