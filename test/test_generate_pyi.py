import pytest

from markmodule.generate_pyi import calculate_hash, generate_side_by_side_pyi

MARKDOWN = "# Doc\n\n```python\ndef add(a: int, b: int) -> int:\n    return a + b\n```\n"


def test_writes_a_stub_and_reuses_it(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "sums.py.md").write_text(MARKDOWN, encoding="utf-8")
    generate_side_by_side_pyi("sums")
    stub = tmp_path / "sums.pyi"
    assert "def add(a: int, b: int) -> int" in stub.read_text(encoding="utf-8")

    # The hash on the first line matches, so an unchanged file is left alone.
    edited = stub.read_text(encoding="utf-8") + "# mine\n"
    stub.write_text(edited, encoding="utf-8")
    generate_side_by_side_pyi("sums")
    assert stub.read_text(encoding="utf-8") == edited


def test_stub_goes_next_to_the_markdown(tmp_path, monkeypatch):
    source = tmp_path / "source"
    elsewhere = tmp_path / "elsewhere"
    source.mkdir()
    elsewhere.mkdir()
    (source / "sums.py.md").write_text(MARKDOWN, encoding="utf-8")
    monkeypatch.syspath_prepend(str(source))
    monkeypatch.chdir(elsewhere)
    generate_side_by_side_pyi("sums")
    assert (source / "sums.pyi").exists()
    assert not list(elsewhere.iterdir())


def test_missing_markdown_is_an_error(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(TypeError, match="Can't find nowhere"):
        generate_side_by_side_pyi("nowhere")


def test_hash_is_stable():
    assert calculate_hash("a") == calculate_hash("a") != calculate_hash("b")
