from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

DEFAULT_MODEL = "llama3-8b-8192"

def groq_chat(prompt: str, system: str = None) -> str:
    messages = []
    
    if system:
        messages.append({"role": "system", "content": system})
    
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=messages,
        temperature=0.3,
        max_tokens=512
    )

    return response.choices[0].message.content
