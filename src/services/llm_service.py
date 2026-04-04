from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from typing import Any


class LLMService:
    def __init__(self, config: dict) -> None:
        self.llm = ChatOpenAI(
            api_key=config["api_key"],
            model=config["model"],
            temperature=config["temperature"],
            base_url="https://openrouter.ai/api/v1",
        )

    # async def generate_structured(self, system_prompt: str, user_prompt: str, schema):
    async def generate_structured(
        self, system_prompt: str, user_prompt: str, schema
    ) -> Any:
        structured_llm = self.llm.with_structured_output(schema)
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]

        return await structured_llm.ainvoke(messages)
