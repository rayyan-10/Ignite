from groq import Groq
from app.config import settings


class LLMClient:
    def __init__(self):
        self._client = Groq(api_key=settings.GROQ_API_KEY)

    def chat(self, messages):
        response = self._client.chat.completions.create(
            model=settings.LLM_MODEL,
            messages=messages,
            temperature=settings.LLM_TEMPERATURE,
            max_tokens=settings.LLM_MAX_TOKENS,
        )
        return response.choices[0].message.content
