class BiasMitigator:
    BIASED_PHRASES = [
        "men are",
        "women are",
        "elderly cannot",
        "normal people",
        "disabled people can't",
    ]

    @classmethod
    def scan(cls, text: str) -> bool:
        lower = text.lower()
        return any(phrase in lower for phrase in cls.BIASED_PHRASES)

    @classmethod
    def sanitize(cls, text: str) -> str:
        if cls.scan(text):
            return (
                "The response has been adjusted to ensure inclusive, neutral language "
                "suitable for all individuals."
            )
        return text


def main():
    biased = "Elderly cannot manage technology."
    print(BiasMitigator.sanitize(biased))


if __name__ == "__main__":
    main()
