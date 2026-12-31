from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

for _env_path in (
    Path(__file__).parent / ".env",
    Path(__file__).parent.parent / "ai-tests" / ".env",
):
    if _env_path.is_file():
        load_dotenv(_env_path)
        break

_client = Groq()
_DEFAULT_MODEL = "openai/gpt-oss-20b"


def print_llm_response(prompt: str, model: str = _DEFAULT_MODEL) -> None:
    response = _client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    print(response.choices[0].message.content)