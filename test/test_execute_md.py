import codecs
import subprocess
import sys

from markmodule.execute_md import decode, markdown_search, register

FENCED = b"# Title\n\n```python\nx = 1\n```\n"
SOURCE = "\n\n\nx = 1\n\n"


def test_decode_keeps_only_python_blocks():
    assert decode(FENCED) == (SOURCE, len(FENCED))


def test_search_answers_only_to_its_own_name():
    assert markdown_search("utf-8") is None
    assert markdown_search("markdown").name == "markdown"


def test_registered_codec_decodes_whole_and_in_chunks():
    register()
    assert FENCED.decode("markdown") == SOURCE
    decoder = codecs.getincrementaldecoder("markdown")()
    # The fence is split across chunks, so nothing may come out early.
    assert decoder.decode(FENCED[:15]) == ""
    assert decoder.decode(FENCED[15:], final=True) == SOURCE
    assert decoder.decode(b"", final=True) == ""


def test_python_runs_a_markdown_file(tmp_path):
    """Needs the .pth file, so this also checks that it was installed."""
    script = tmp_path / "script.md"
    script.write_text(
        "# coding: markdown\n\n```python\nprint('one')\nprint('two')\n```\n\nprose\n\n```python\n1 / 0\n```\n",
        encoding="utf-8",
    )
    result = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, check=False, timeout=60)
    assert result.stdout.split() == ["one", "two"]
    assert 'script.md", line 11' in result.stderr
    assert "ZeroDivisionError" in result.stderr
