import os

DEFAULT_URL = "https://api.example.com"


def api_url() -> str:
    return os.environ.get("SANDBOX_API_URL", DEFAULT_URL)


def debug_enabled() -> bool:
    return os.environ.get("SANDBOX_DEBUG", "").lower() in {"1", "true", "yes"}