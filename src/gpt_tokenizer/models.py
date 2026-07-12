"""Supported models and interactive model selection."""

from __future__ import annotations

from . import ansi

MODELS: list[str] = ["gpt2", "gpt-3.5-turbo", "gpt-4", "gpt-4o"]

DEFAULT_MODEL = "gpt-4o"


def select_model(current: str) -> str:
    """Prompt the user to pick a model.

    Accepts either the 1-based menu number or the model name. Returns the newly
    selected model, or ``current`` unchanged on invalid/empty input.
    """
    print(f"   {ansi.fg(233)}Select model{ansi.RESET}")
    for i, name in enumerate(MODELS, start=1):
        print(f"    {ansi.fg(141)}{i}. {name}{ansi.RESET}")

    choice = input(f"{ansi.fg(240)}    > {ansi.RESET}").strip().rstrip(".")

    selected: str | None = None
    if choice.isdigit() and 1 <= int(choice) <= len(MODELS):
        selected = MODELS[int(choice) - 1]
    elif choice in MODELS:
        selected = choice

    if selected is None:
        print(f"   {ansi.fg(240)}Invalid model selection{ansi.RESET}")
        return current

    print(f"   {ansi.fg(240)}Model is set to {ansi.fg(117)}{selected}{ansi.RESET}")
    return selected
