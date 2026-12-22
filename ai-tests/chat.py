import json
from pathlib import Path

from groq import Groq 
from dotenv import load_dotenv 

load_dotenv(Path(__file__).parent / ".env")

client = Groq()

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "user", "content": "Reply with one short sentence so I know the API works."},
    ],
)

print(json.dumps(response.model_dump(), indent=2, default=str))
