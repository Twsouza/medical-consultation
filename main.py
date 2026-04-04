import asyncio
from src.config import config
from src.services.llm_service import LLMService
from src.graph.graph import build_appointment_graph
from src.graph.state import GraphState


async def main():
    llm_service = LLMService(config)
    graph = build_appointment_graph(llm_service)

    state = GraphState(
        messages=[
            "Quero agendar uma consulta com Dr. Alicio amanhã às 14h, meu nome é João"
        ]
    )
    result = await graph.ainvoke(state)

    print(result)


if __name__ == "__main__":
    asyncio.run(main())
