class ClinicalValidator:
    FORBIDDEN = ["diagnose", "prescribe", "stop medication"]

    DISCLAIMER = (
        "\n\nThis is educational information only. "
        "Consult a healthcare professional."
    )

    @classmethod
    def validate(cls, text: str) -> str:
        lower = text.lower()
        for term in cls.FORBIDDEN:
            if term in lower:
                raise ValueError("Clinical safety violation")
        return text + cls.DISCLAIMER


def main():
    print(ClinicalValidator.validate("General health info"))


if __name__ == "__main__":
    main()
