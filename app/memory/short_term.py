from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(k=5)

def save_turn(response: str):
    memory.save_context(
        {"input": "[SANITIZED]"},
        {"output": response}
    )
