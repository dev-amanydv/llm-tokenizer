"""Tests for the tiktoken-backed encode wrapper and model selection."""

from __future__ import annotations

import pytest
from prompt_toolkit.input.defaults import create_pipe_input
from prompt_toolkit.output import DummyOutput

from gpt_tokenizer import encode
from gpt_tokenizer.cli import _build_session
from gpt_tokenizer.models import DEFAULT_MODEL, MODELS, select_model


def test_encode_roundtrips_to_original_text():
    text = "hello world"
    tokens = encode(text, DEFAULT_MODEL)
    reconstructed = b"".join(byte for _id, byte in tokens).decode("utf-8")
    assert reconstructed == text


def test_encode_roundtrips_multi_paragraph_text():
    text = "First paragraph.\n\nSecond paragraph."
    tokens = encode(text, DEFAULT_MODEL)
    reconstructed = b"".join(byte for _id, byte in tokens).decode("utf-8")
    assert reconstructed == text


def _prompt_once(keystrokes):
    """Feed ``keystrokes`` to a session and return the submitted text."""
    with create_pipe_input() as inp:
        inp.send_text(keystrokes)
        session = _build_session(input=inp, output=DummyOutput())
        return session.prompt()


def test_enter_submits_current_line():
    assert _prompt_once("hello world\r") == "hello world"


def test_alt_enter_inserts_newline_and_enter_submits():
    assert _prompt_once("first\x1b\rsecond\r") == "first\nsecond"


def test_ctrl_j_inserts_newline():
    assert _prompt_once("first\nsecond\r") == "first\nsecond"


def test_shift_enter_sequence_inserts_newline():
    assert _prompt_once("first\x1b[13;2usecond\r") == "first\nsecond"


def test_encode_preserves_repeated_tokens():
    tokens = encode("hi hi hi hi", "gpt2")
    ids = [tid for tid, _byte in tokens]
    assert len(ids) > len(set(ids))  


def test_encode_returns_id_bytes_pairs():
    tokens = encode("abc", DEFAULT_MODEL)
    assert tokens
    for tid, byte in tokens:
        assert isinstance(tid, int)
        assert isinstance(byte, bytes)


@pytest.mark.parametrize("choice", ["1", "gpt2"])
def test_select_model_accepts_number_and_name(monkeypatch, choice):
    monkeypatch.setattr("builtins.input", lambda _prompt="": choice)
    assert select_model(DEFAULT_MODEL) == "gpt2"


def test_select_model_keeps_current_on_invalid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _prompt="": "nonsense")
    assert select_model(DEFAULT_MODEL) == DEFAULT_MODEL


def test_default_model_is_a_known_model():
    assert DEFAULT_MODEL in MODELS
