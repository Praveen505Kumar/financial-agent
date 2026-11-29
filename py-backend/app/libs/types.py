from typing import Any, Literal, TypedDict

from langgraph.graph import END


class GraphState(TypedDict, total=False):
    messages: list[dict[str, Any]]
    route_to: (
        Literal[
            "file_processing",
            "direct_response",
            "financial_analysis",
            "llm_router",
            END,
            "prepare_analysis",
            "perform_reasoning",
            "tool_executor",
            "format_response",
        ]
        | None
    )
    model: str
    model_id: str
    region: str
    file_data: dict[str, Any] | None
    extracted_text: str
    llm_classification: str | None
    response: str | None
    answer: str | None
    metadata: dict[str, Any]
    session_id: str | None
    thought_callback: Any | None
    action_groups: list[dict[str, Any]]
    tool_server_mapping: dict[str, str]
    query: str
    instruction: str
    server_urls: list[str]
    thought_history: list[dict[str, Any]]
    analyzer: Any
    next: str | None
    invocation_id: str | None
    tool_result: dict[str, Any] | None
    tool_error: str | None
    return_control_info: dict[str, Any] | None
    tool_execution: dict[str, Any] | None
