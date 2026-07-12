"""Terminal rendering: banner, prompts and colorized token output."""

from __future__ import annotations

from itertools import cycle

from . import ansi
from .tokenizer import Token

PROMPT = f"{ansi.fg(105)}❯ {ansi.RESET}"
CONT_PROMPT = f"{ansi.fg(240)}… {ansi.RESET}"

_TOKEN_BG_COLORS = [117, 216, 183, 156, 210, 222, 153, 181]
_TOKEN_FG = 232
_NEWLINE_GLYPH = "⏎"

_ACCENT = ansi.fg(105)
_TITLE = ansi.fg(153)
_DIM = ansi.fg(240)
_VALUE = ansi.fg(117)
_RULE = f"{_DIM}{'─' * 54}{ansi.RESET}"


def banner(model: str) -> None:
    print(f"{_ACCENT}{'─' * 54}{ansi.RESET}")
    print(
        f"  {_TITLE}GPT-TOKENIZER{ansi.RESET} "
        f"{_DIM}— see how your text splits into tokens{ansi.RESET}"
    )
    print(f"{_ACCENT}{'─' * 54}{ansi.RESET}\n")
    print(
        f"  {_DIM}model{ansi.RESET} {_VALUE}{model}{ansi.RESET}"
        f"    {_DIM}commands  /model  /clear  /help  /bye{ansi.RESET}"
    )
    print(
        f"  {_DIM}press {ansi.RESET}{_VALUE}Enter{ansi.RESET}{_DIM} to tokenise · "
        f"{ansi.RESET}{_VALUE}Shift/Alt-Enter{ansi.RESET}{_DIM} for a newline · "
        f"{ansi.RESET}{_VALUE}Ctrl-D{ansi.RESET}{_DIM} to quit{ansi.RESET}\n"
    )


def clear_screen(model: str) -> None:
    """Clear the terminal and redraw the banner."""
    print(ansi.CLEAR_SCREEN, end="")
    banner(model)


def tokens(token_list: list[Token]) -> None:
    """Print each token on a cycling colored background, then a summary.

    Newlines inside the text are shown as a dim ``⏎`` glyph followed by an
    actual line break, so multi-line and multi-paragraph input renders with its
    original layout instead of running together.
    """
    if not token_list:
        return

    print()
    char_count = 0
    for token, color in zip(token_list, cycle(_TOKEN_BG_COLORS)):
        text = token[1].decode("utf-8", errors="replace")
        char_count += len(text)

        segments = text.split("\n")
        for i, segment in enumerate(segments):
            if segment:
                print(f"{ansi.bg(color)}{ansi.fg(_TOKEN_FG)}{segment}{ansi.RESET}", end="")
            if i < len(segments) - 1:
                print(f"{ansi.fg(238)}{_NEWLINE_GLYPH}{ansi.RESET}")

    print(
        f"\n\n  {_DIM}tokens{ansi.RESET} {_VALUE}{len(token_list)}{ansi.RESET}"
        f"    {_DIM}chars{ansi.RESET} {_VALUE}{char_count}{ansi.RESET}"
    )
    print(f"{_RULE}\n")
