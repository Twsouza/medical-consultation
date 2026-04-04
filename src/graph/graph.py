from langgraph.graph import StateGraph, START, END
from src.services.llm_service import LLMService
from src.services.appointment_service import schedule_appointment, cancel_appointment
from src.graph.nodes.identify_intent_node import create_identify_intent_node
from src.graph.nodes.scheduler_node import create_scheduler_node
from src.graph.nodes.canceller_node import create_canceller_node
from src.graph.nodes.message_generator_node import create_message_generator_node
from src.graph.state import GraphState


def build_appointment_graph(llm_service: LLMService):
    workflow = StateGraph(GraphState)

    workflow.add_node("identify_intent", create_identify_intent_node(llm_service))
    workflow.add_node("schedule", create_scheduler_node(schedule_appointment))
    workflow.add_node("cancel", create_canceller_node(cancel_appointment))
    workflow.add_node("message", create_message_generator_node(llm_service))

    workflow.add_edge(START, "identify_intent")
    workflow.add_edge("schedule", "message")
    workflow.add_edge("cancel", "message")
    workflow.add_edge("message", END)

    workflow.add_conditional_edges(
        "identify_intent",
        lambda state: (
            state.intent if state.intent in ["schedule", "cancel"] else "message"
        ),
        {
            "schedule": "schedule",
            "cancel": "cancel",
            "message": "message",
        },
    )

    return workflow.compile()
