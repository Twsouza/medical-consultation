import os
from dotenv import load_dotenv

load_dotenv()

api_key: str | None = os.getenv("OPENROUTER_API_KEY")
model = os.getenv("OPENROUTER_MODEL", "arcee-ai/trinity-large-preview:free")
temperature = float(os.getenv("OPENROUTER_TEMPERATURE", "0.7"))

if api_key is None:
  raise ValueError("OPENROUTER_API_KEY environment variable is not set.")

config = {
  "api_key": api_key,
  "model": model,
  "temperature": temperature,
}
