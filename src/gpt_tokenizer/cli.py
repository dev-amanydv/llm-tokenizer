"""Interactive REPL for the GPT tokenizer visualiser."""

from __future__ import annotations

from prompt_toolkit import ANSI, PromptSession
from prompt_toolkit.input.ansi_escape_sequences import ANSI_SEQUENCES
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.keys import Keys

from . import ansi, render
from .models import DEFAULT_MODEL, select_model
from .tokenizer import encode

for _seq in ("\x1b[13;2u", "\x1b[27;2;13~"):
    ANSI_SEQUENCES.setdefault(_seq, Keys.ControlJ)

_HELP = "\n".join(
    f"  {ansi.fg(240)}{name}{ansi.RESET}  {ansi.fg(240)}{desc}{ansi.RESET}"
    for name, desc in (
        ("/model", " switch the encoding model"),
        ("/clear", " clear the screen"),
        ("/help ", " show this help"),
        ("/bye  ", " exit"),
    )
)


def _build_session(**kwargs) -> PromptSession:
    """A multi-line prompt where Enter submits and Shift/Alt-Enter adds a line.

    ``multiline=True`` lets a single input span several lines. Enter is rebound
    to submit; Option/Alt-Enter and Ctrl-J insert a newline (as does Shift-Enter
    in terminals that report it distinctly) so paragraphs can be typed or pasted.
    """
    bindings = KeyBindings()

    @bindings.add("enter")
    def _submit(event) -> None:
        event.current_buffer.validate_and_handle()

    @bindings.add("escape", "enter")  # Option/Alt-Enter
    @bindings.add("c-j")  # Ctrl-J, and Shift-Enter where the terminal maps it
    def _newline(event) -> None:
        event.current_buffer.insert_text("\n")

    def _continuation(width, line_number, is_soft_wrap):
        return ANSI(render.CONT_PROMPT)

    return PromptSession(
        multiline=True,
        key_bindings=bindings,
        prompt_continuation=_continuation,
        **kwargs,
    )


def run() -> None:
    """Start the read-eval-print loop until the user exits."""
    model = DEFAULT_MODEL
    render.banner(model)

    session = _build_session()

    while True:
        try:
            text = session.prompt(ANSI(render.PROMPT))
        except KeyboardInterrupt:
            continue
        except EOFError:
            print()
            break

        stripped = text.strip()
        if not stripped:
            continue

        if "\n" not in text and stripped.startswith("/"):
            command = stripped
            if command == "/model":
                model = select_model(model)
            elif command == "/clear":
                render.clear_screen(model)
            elif command in ("/bye", "/exit", "/quit"):
                break
            elif command == "/help":
                print(_HELP)
            else:
                print(_HELP)
            continue

        render.tokens(encode(text, model))
