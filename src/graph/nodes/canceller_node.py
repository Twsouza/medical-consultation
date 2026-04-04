from src.graph.state import GraphState


def create_canceller_node(cancel_fn):
    async def canceller_node(state: GraphState) -> dict:
        try:
            data = {
                "professional_id": state.professional_id,
                "datetime": state.datetime,
                "patient_name": state.patient_name,
            }
            result = cancel_fn(data)
            return {"action_success": result}
        except Exception as e:
            return {"action_success": False, "action_error": str(e)}

    return canceller_node
