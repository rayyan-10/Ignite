import re


class PIIRedactor:
    PATTERNS = {
        "phone": r"\b\d{10}\b",
        "email": r"\S+@\S+\.\S+",
    }

    @classmethod
    def redact(cls, text: str) -> str:
        for k, v in cls.PATTERNS.items():
            text = re.sub(v, f"[REDACTED:{k}]", text)
        return text


def main():
    print(PIIRedactor.redact("Call me at 9876543210"))


if __name__ == "__main__":
    main()
