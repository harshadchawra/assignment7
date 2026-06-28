# llm_gateway.py

from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class LLMGateway:
    def __init__(self):
        self.client = OpenAI()

    def generate_structured(self, prompt: str, schema: type[BaseModel]):
        response = self.client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format=schema
        )
        return response.choices[0].message.parsed
