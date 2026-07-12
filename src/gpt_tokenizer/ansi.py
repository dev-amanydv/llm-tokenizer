
from __future__ import annotations

ESC = "\033["
RESET = f"{ESC}0m"

CLEAR_SCREEN = f"{ESC}2J{ESC}H"


def fg(code: int) -> str:
    return f"{ESC}38;5;{code}m"


def bg(code: int) -> str:
    return f"{ESC}48;5;{code}m"
