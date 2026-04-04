from src.graph.state import GraphState


def create_scheduler_node(schedule_fn):
    async def scheduler_node(state: GraphState) -> dict:
        try:
            data = {
                "professional_id": state.professional_id,
                "datetime": state.datetime,
                "patient_name": state.patient_name,
            }
            result = schedule_fn(data)
            return {"action_success": result}
        except Exception as e:
            return {"action_success": False, "action_error": str(e)}

    return scheduler_node
