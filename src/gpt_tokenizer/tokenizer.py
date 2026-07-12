"""Thin wrapper around tiktoken for tokenizing text."""

from __future__ import annotations

import tiktoken

Token = tuple[int, bytes]


def encode(text: str, model: str) -> list[Token]:
    """Tokenize ``text`` with the encoding for ``model``.

    Returns the tokens in the order they appear in ``text`` as ``(id, bytes)``
    pairs. A list (not a dict) is used so repeated tokens are preserved.
    """
    enc = tiktoken.encoding_for_model(model)
    tokens = enc.encode(text)
    token_bytes = enc.decode_tokens_bytes(tokens)
    return list(zip(tokens, token_bytes))
