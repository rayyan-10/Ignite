from app.extraction.intent import extract_intent
from app.extraction.emotion import detect_emotion
from app.graph import build_graph
from app.memory import save_to_memory

graph = build_graph()

def run():
    while True:
        text = input("\nUser: ")

        intent = extract_intent(text)
        emotion, score = detect_emotion(text)

        state = {
            "user_input": text,
            "intent": intent,
            "emotion": emotion,
            "emotion_score": score,
            "memory": [],
            "response": None
        }

        result = graph.invoke(state)

        save_to_memory(result["response"])
        print("AI:", result["response"])

if __name__ == "__main__":
    run()
