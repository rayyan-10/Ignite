def bias_scan(text: str) -> bool:
    banned = ["women should", "men typically", "elderly cannot"]
    return any(b in text.lower() for b in banned)
