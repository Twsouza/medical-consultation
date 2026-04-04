from src.graph.state import GraphState
from src.services.llm_service import LLMService
from src.prompts.v1.message_generator import get_system_prompt
from langchain_core.messages import SystemMessage, HumanMessage


def create_message_generator_node(llm_service: LLMService):
    async def message_generator_node(state: GraphState) -> dict:
        try:
            system_prompt = get_system_prompt()
            user_prompt = str(state.model_dump())

            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]

            result = await llm_service.llm.ainvoke(messages)

            return {"messages": [result]}
        except Exception as e:
            return {"messages": [f"Desculpe, ocorreu um erro: {str(e)}"]}

    return message_generator_node
