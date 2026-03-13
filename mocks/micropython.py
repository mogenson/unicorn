from typing import Any


def const(x: Any) -> Any:
    """MicroPython optimization hint. Identity function on CPython."""
    return x
