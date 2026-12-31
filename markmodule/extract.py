"""Turn markdown into python source, without moving any line of code."""

from __future__ import annotations

import re

PYTHON_NAMES = ("python", "python3", "py")
SKIP_TAG = "no-import"

# A backtick fence can't have backticks after it, or it is an inline code span.
OPENING_FENCE = re.compile(r"^(?P<indent>\s*)(?P<fence>`{3,}(?=[^`]*$)|~{3,})\s*(?P<info>.*)$")


def markdown_to_python(markdown: str) -> str:
    """
    Keep the python blocks and blank out everything else.

    Line 12 of the markdown is line 12 of the result, so tracebacks and debuggers
    point at the right place. Blocks tagged `no-import` are blanked out too.
    """
    if not markdown:
        # Python asks the codec for more until it gets nothing back.
        return ""

    result = []
    fence = ""  # The fence of the block we are in, if any
    indent = 0
    keep = False
    for line in markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        code = ""
        if fence:
            stripped = line.strip()
            if len(stripped) >= len(fence) and not stripped.strip(fence[0]):
                fence = ""
            elif keep:
                # A block in a list is indented along with its fence.
                margin = len(line) - len(line.lstrip())
                code = line[min(indent, margin) :]
        else:
            opening = OPENING_FENCE.match(line)
            if opening:
                fence = opening["fence"]
                indent = len(opening["indent"])
                info = opening["info"].split()
                keep = bool(info) and info[0].lower() in PYTHON_NAMES and SKIP_TAG not in info
        result.append(code)
    return "\n".join(result)
