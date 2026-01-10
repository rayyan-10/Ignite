from dotenv import load_dotenv
load_dotenv()   
import os
from dataclasses import dataclass
from typing import Literal



# -----------------------------
# Environment Utilities
# -----------------------------
def _get_env(name: str, required: bool = False, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if required and not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


# -----------------------------
# Centralized Immutable Config
# -----------------------------
@dataclass(frozen=True)
class Settings:
    """
    Immutable application configuration.
    Loaded once at startup. Fails fast on misconfiguration.
    """

    # === Runtime environment ===
    ENV: Literal["dev", "staging", "prod"] = _get_env("ENV", default="dev")

    DEBUG: bool = ENV == "dev"

    # === API keys / secrets ===
    GROQ_API_KEY: str = _get_env("GROQ_API_KEY", required=True)
    SUPABASE_URL: str = _get_env("SUPABASE_URL", required=True)
    SUPABASE_KEY: str = _get_env("SUPABASE_KEY", required=True)

    # === LLM configuration ===
    LLM_MODEL: str = _get_env(
        "LLM_MODEL",
        default="openai/gpt-oss-120b",
    )
    LLM_TEMPERATURE: float = float(_get_env("LLM_TEMPERATURE", default="0.3"))
    LLM_MAX_TOKENS: int = int(_get_env("LLM_MAX_TOKENS", default="1024"))

    LLM_TIMEOUT_SECONDS: int = int(_get_env("LLM_TIMEOUT_SECONDS", default="30"))
    LLM_MAX_RETRIES: int = int(_get_env("LLM_MAX_RETRIES", default="2"))
    LLM_ENABLE_TOOLS: bool = _get_env("LLM_ENABLE_TOOLS", default="true").lower() == "true"

    # === Security / compliance ===
    ENCRYPTION_KEY: str = _get_env("ENCRYPTION_KEY", required=True)

    ENABLE_PII_REDACTION: bool = (
        _get_env("ENABLE_PII_REDACTION", default="true").lower() == "true"
    )
    ENABLE_CLINICAL_GUARDRAILS: bool = (
        _get_env("ENABLE_CLINICAL_GUARDRAILS", default="true").lower() == "true"
    )

    # === Memory ===
    SHORT_TERM_MEMORY_TTL_SECONDS: int = int(
        _get_env("SHORT_TERM_MEMORY_TTL_SECONDS", default="1800")
    )


# Singleton-style access (import-safe)
settings = Settings()


# -----------------------------
# Smoke Test
# -----------------------------
def main() -> None:
    print("Configuration loaded successfully:")
    for field, value in settings.__dict__.items():
        masked = "***" if "KEY" in field else value
        print(f"{field}: {masked}")


if __name__ == "__main__":
    main()
