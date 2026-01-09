import re

PII_PATTERNS = [
    r"\b\d{10}\b",
    r"\b\d{3}-\d{2}-\d{4}\b",
    r"\b[A-Z][a-z]+ [A-Z][a-z]+\b"
]

def redact_pii(text: str) -> str:
    for p in PII_PATTERNS:
        text = re.sub(p, "[REDACTED]", text)
    return text
