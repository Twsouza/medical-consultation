# Medical Consultation Chatbot

This repository contains a medical consultation chatbot built with Python and OpenRouter. It allows users to schedule and cancel medical appointments through a conversational terminal interface, using LangGraph to orchestrate the conversation flow and a language model to understand user intents and generate responses.

## How it works

`main.py` is the entry point of the application. It loads the configuration (API key, model, etc.), initializes the LLM Service, and builds the LangGraph workflow.

The workflow consists of three stages:

1. **Intent identification** — the LLM analyzes the user's message and determines the intent: schedule, cancel, or unknown.
2. **Routing** — a conditional edge routes execution to the appropriate node based on the identified intent.
3. **Response generation** — the selected node processes the request and the LLM generates a friendly response to the user.

## Future improvements

The scheduling logic currently simulates database operations. This could be extended by integrating a real database for availability checks, or an external calendar API such as Google Calendar. These integrations could be implemented using MCP (Model Context Protocol).

## Setup

1. Clone the repository and install dependencies:
```bash
uv sync
```

2. Create a `.env` file based on the example:
```bash
cp .env.example .env
```

3. Add your OpenRouter API key to the `.env` file:
```
OPENROUTER_API_KEY=your_api_key_here
```

4. Run the application:
```bash
uv run main.py
```
