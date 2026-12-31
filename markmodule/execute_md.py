"""
Codec that lets Python run a Markdown file by executing its fenced Python blocks.

Start the file with the heading `# coding: markdown`, then run `python file.md`.
"""

from __future__ import annotations

import codecs
from encodings import utf_8

from markmodule.extract import markdown_to_python


def decode(input_bytes, errors="strict"):
    """Decode markdown to the python in it."""
    text = bytes(input_bytes).decode("utf-8", errors=errors)
    return markdown_to_python(text), len(input_bytes)


class IncrementalDecoder(codecs.BufferedIncrementalDecoder):
    """Hold input until the end, since a fence can span chunks."""

    # pylint: disable=redefined-builtin
    def _buffer_decode(self, input, errors, final):
        if final:
            return decode(input, errors)
        return "", 0


def markdown_search(name: str) -> codecs.CodecInfo | None:
    """Return the codec when Python looks up the name "markdown"."""
    if name != "markdown":
        return None

    return codecs.CodecInfo(
        name="markdown",
        encode=utf_8.encode,
        decode=decode,
        incrementalencoder=utf_8.IncrementalEncoder,
        incrementaldecoder=IncrementalDecoder,
    )


def register():
    """Make "markdown" available as a source encoding."""
    codecs.register(markdown_search)
