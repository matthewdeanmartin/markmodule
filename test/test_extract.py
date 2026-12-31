import pytest

from markmodule import markdown_to_python


def block(info, fence="```"):
    return f"{fence}{info}\nx = 1\n{fence}\n"


@pytest.mark.parametrize("info", ["python", "py", "python3", "Python", " python", 'python title="x"'])
@pytest.mark.parametrize("fence", ["```", "~~~", "`````"])
def test_python_fences_are_kept(info, fence):
    assert markdown_to_python(block(info, fence)).strip() == "x = 1"


@pytest.mark.parametrize("info", ["", "bash", "pycon", "python no-import", 'py title="x" no-import'])
def test_other_fences_are_not(info):
    assert markdown_to_python(block(info)).strip() == ""


def test_code_stays_on_its_line():
    markdown = "# Title\r\n\r\nprose\r\n" + block("python") + "\n\nmore\n" + block("py")
    source = markdown_to_python(markdown).split("\n")
    assert len(source) == len(markdown.split("\n"))
    assert [number for number, line in enumerate(source, 1) if line == "x = 1"] == [5, 11]


def test_block_in_a_list_is_dedented():
    markdown = "- item\n\n  ```python\n  if True:\n      x = 1\n\n  ```\n"
    assert markdown_to_python(markdown).strip() == "if True:\n    x = 1"


def test_inner_fences_do_not_close_the_block():
    markdown = "````python\nx = '''\n```\n~~~~\n'''\n````\nprose\n"
    assert markdown_to_python(markdown).strip() == "x = '''\n```\n~~~~\n'''"


def test_inline_code_does_not_open_a_block():
    assert markdown_to_python("```python``` is a fence\nprose\n").strip() == ""


def test_unclosed_block_runs_to_the_end():
    assert markdown_to_python("```python\nx = 1").strip() == "x = 1"


def test_nothing_in_nothing_out():
    assert markdown_to_python("") == ""
