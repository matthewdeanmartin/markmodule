import codecs
import io

import pytest

from markmodule.execute_md import StreamReader, decode, markdown_search, register

FENCED = b"# Title\n\n```python\nx = 1\n```\n\nprose\n\n```py\ny = 2\n```\n"


def test_decode_keeps_only_python_blocks():
    assert decode(FENCED) == ("x = 1\n\ny = 2", len(FENCED))


@pytest.mark.parametrize("text", [b"", b"no code here", b"```bash\nls\n```\n", b"```python\n```\n"])
def test_decode_without_python_returns_nothing(text):
    assert decode(text) == ("", len(text))


def test_search_answers_only_to_its_own_name():
    assert markdown_search("utf-8") is None
    assert markdown_search("markdown").name == "markdown"


def test_registered_codec_decodes_whole_and_in_chunks():
    register()
    assert FENCED.decode("markdown") == "x = 1\n\ny = 2"
    decoder = codecs.getincrementaldecoder("markdown")()
    # The fence is split across chunks, so nothing may come out early.
    assert decoder.decode(FENCED[:20]) == ""
    assert decoder.decode(FENCED[20:], final=True) == "x = 1\n\ny = 2"


def test_stream_reader_reads_the_python_blocks():
    reader = StreamReader(io.BytesIO(FENCED))
    assert reader.read() == "x = 1\n\ny = 2"
