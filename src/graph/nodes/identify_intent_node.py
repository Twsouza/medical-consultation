from src.graph.state import GraphState
from src.services.llm_service import LLMService
from src.prompts.v1.identify_intent import (
    get_system_prompt,
    get_user_prompt,
    IntentSchema,
)
from src.services.appointment_service import professionals


def create_identify_intent_node(llm_service: LLMService):
    async def identify_intent_node(state: GraphState) -> dict:
        try:
            # lê o estado
            input = state.messages[-1]

            # chama o LLM
            system_prompt = get_system_prompt(professionals)
            user_prompt = get_user_prompt(input)
            result = await llm_service.generate_structured(
                system_prompt,
                user_prompt,
                IntentSchema,
            )

            # retorna os campos atualizados
            return result.model_dump()
        except Exception as e:
            return {"intent": "unkown", "error": str(e)}

    return identify_intent_node
