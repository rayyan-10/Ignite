from typing import Dict, Any

from cryptography.fernet import Fernet, InvalidToken

from app.config import settings


# -----------------------------
# Encryptor (low-level)
# -----------------------------
class Encryptor:
    """
    Symmetric encryptor for data-at-rest.
    Used ONLY in the DB layer.
    """

    def __init__(self) -> None:
        if not settings.ENCRYPTION_KEY:
            raise RuntimeError("ENCRYPTION_KEY is not set")

        # Fernet key must be URL-safe base64 (32 bytes)
        self._cipher = Fernet(settings.ENCRYPTION_KEY.encode())

    def encrypt(self, value: str) -> str:
        return self._cipher.encrypt(value.encode("utf-8")).decode("utf-8")

    def decrypt(self, value: str) -> str:
        return self._cipher.decrypt(value.encode("utf-8")).decode("utf-8")


# Singleton encryptor (infra-only)
_encryptor = Encryptor()


# -----------------------------
# Record-level helpers
# -----------------------------
# Fields that should be encrypted at rest
ENCRYPTED_FIELDS = {
    "bp",
    "blood_pressure",
    "glucose",
    "blood_glucose",
    "notes",
}


def encrypt_record(record: Dict[str, Any]) -> Dict[str, Any]:
    """
    Encrypts sensitive fields in a DB record.
    Non-sensitive fields are passed through unchanged.
    """
    encrypted: Dict[str, Any] = {}

    for key, value in record.items():
        if key in ENCRYPTED_FIELDS and isinstance(value, str):
            encrypted[key] = _encryptor.encrypt(value)
        else:
            encrypted[key] = value

    return encrypted


def decrypt_record(record: Dict[str, Any]) -> Dict[str, Any]:
    """
    Decrypts sensitive fields in a DB record.
    Fails safely if data is already plaintext or corrupted.
    """
    decrypted: Dict[str, Any] = {}

    for key, value in record.items():
        if key in ENCRYPTED_FIELDS and isinstance(value, str):
            try:
                decrypted[key] = _encryptor.decrypt(value)
            except (InvalidToken, ValueError):
                # Fail safe: return original value
                decrypted[key] = value
        else:
            decrypted[key] = value

    return decrypted


# -----------------------------
# Smoke Test
# -----------------------------
def main() -> None:
    example = {
        "user_id": "demo",
        "created_at": "2026-01-10",
        "bp": "120/80",
        "glucose": "110",
        "notes": "Felt fine",
    }

    enc = encrypt_record(example)
    dec = decrypt_record(enc)

    print("Original:", example)
    print("Encrypted:", enc)
    print("Decrypted:", dec)


if __name__ == "__main__":
    main()
