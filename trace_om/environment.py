"""Read TRACE-OM settings while honoring earlier experiment and spending limits."""

import os


def getenv(name: str, default=None):
    value = os.environ.get(name)
    if value is None and name.startswith("TRACE_"):
        value = os.environ.get("EXACT_" + name.removeprefix("TRACE_"))
    return default if value is None else value


def require_env(name: str) -> str:
    value = getenv(name)
    if value is None:
        raise KeyError(name)
    return value


def prefixed_env(prefix: str) -> dict[str, str]:
    """Collect active settings under their current names, including inherited values."""
    legacy_prefix = prefix.replace("TRACE_", "EXACT_", 1)
    settings = {prefix + key.removeprefix(legacy_prefix): value
                for key, value in os.environ.items() if key.startswith(legacy_prefix)}
    settings.update((key, value) for key, value in os.environ.items() if key.startswith(prefix))
    return settings
