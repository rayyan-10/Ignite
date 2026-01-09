def validate_clinical(text: str) -> str:
    banned = ["diagnose", "increase dosage", "stop medication"]
    if any(b in text.lower() for b in banned):
        raise ValueError("Clinical safety violation")

    return text + "\n\nConsult a qualified healthcare professional."
