import importlib
import inspect
import sys
import traceback

import pytest

import markmodule


@pytest.fixture
def folder(tmp_path, monkeypatch):
    """A folder on the python path, with the finder installed"""
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setattr(sys, "meta_path", [markmodule.MdFinder(), *sys.meta_path])
    before = set(sys.modules)
    yield tmp_path
    for name in set(sys.modules) - before:
        del sys.modules[name]


def write(path, code):
    path.parent.mkdir(exist_ok=True)
    path.write_text(f"# Title\n\nprose\n\n```python\n{code}\n```\n", encoding="utf-8")


def test_repo_example(folder):
    import test.hello_module

    assert test.hello_module.hello_world("yo!") == "Hello Worldyo!"


def test_module_knows_its_file_and_source(folder):
    path = folder / "mm_boom.py.md"
    write(path, "def boom():\n    return 1 / 0")
    module = importlib.import_module("mm_boom")
    assert module.__file__ == str(path)
    assert inspect.getsource(module.boom) == "def boom():\n    return 1 / 0\n"
    with pytest.raises(ZeroDivisionError) as error:
        module.boom()
    frame = traceback.extract_tb(error.value.__traceback__)[-1]
    assert (frame.filename, frame.lineno, frame.line) == (str(path), 7, "return 1 / 0")


def test_plain_md_is_not_importable(folder):
    write(folder / "mm_readme.md", "x = 1")
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module("mm_readme")
    with pytest.raises(ValueError, match="rename"):
        markmodule.import_md(str(folder / "mm_readme.md"))


def test_package_and_relative_import(folder):
    write(folder / "mm_package" / "__init__.py.md", "from .sibling import x")
    write(folder / "mm_package" / "sibling.py.md", "x = 9")
    assert importlib.import_module("mm_package").x == 9


def test_py_file_wins_in_the_same_folder(folder):
    write(folder / "mm_both.py.md", "x = 'markdown'")
    (folder / "mm_both.py").write_text("x = 'python'", encoding="utf-8")
    assert importlib.import_module("mm_both").x == "python"


def test_finds_a_file_added_later(folder):
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module("mm_later")
    write(folder / "mm_later.py.md", "x = 1")
    importlib.invalidate_caches()
    assert importlib.import_module("mm_later").x == 1


@pytest.mark.parametrize("name", ["mm_path", "mm_path.py.md"])
def test_import_md_by_path(folder, name):
    write(folder / "mm_path.py.md", "x = 1")
    module = markmodule.import_md(str(folder / name))
    assert module.x == 1
    assert sys.modules["mm_path"] is module


def test_failed_import_leaves_nothing_behind(folder):
    write(folder / "mm_bad.py.md", "1 / 0")
    with pytest.raises(ZeroDivisionError):
        markmodule.import_md(str(folder / "mm_bad"))
    assert "mm_bad" not in sys.modules


def test_import_code_string(folder):
    markmodule.import_code_string("x = 1", "mm_string")
    assert importlib.import_module("mm_string").x == 1
