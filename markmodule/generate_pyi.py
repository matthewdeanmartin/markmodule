"""
Generate .pyi file for .py.md if it doesn't exist by shelling out to mypy
"""

from __future__ import annotations

import os
import sys

from markmodule.extract import markdown_to_python
from markmodule.md_importer import SUFFIX

# The other imports are inside the functions. The .pth file imports this package each
# time python starts, and these are slow.


def find_markdown(module_name: str) -> str:
    """Find a file in the current folder, or in the same places as the .py files"""
    for folder in ["", *sys.path]:
        path = os.path.join(folder, module_name + SUFFIX)
        if os.path.isfile(path):
            return path
    raise TypeError(f"Can't find {module_name}{SUFFIX}")


def calculate_hash(data: str) -> str:
    """Hash it"""
    import hashlib  # pylint: disable=import-outside-toplevel

    return hashlib.sha256(data.encode()).hexdigest()


def generate_side_by_side_pyi(module_name: str) -> None:
    """Read markdown and write a .pyi file next to it for intellisense support"""
    path = find_markdown(module_name)
    with open(path, encoding="utf-8-sig") as reader:
        code = markdown_to_python(reader.read())

    hash_comment = f"# {calculate_hash(code)}\n"
    pyi_name = path[: -len(SUFFIX)] + ".pyi"
    if os.path.exists(pyi_name):
        with open(pyi_name, encoding="utf-8") as prospective_pyi:
            if prospective_pyi.readline() == hash_comment:
                return

    stub = generate_pyi_from_code(code)
    with open(pyi_name, "w", encoding="utf-8") as writer:
        writer.write(f"{hash_comment}\n{stub}")


def generate_pyi_from_code(code_string: str) -> str:
    """Generates pyi contents give source code"""
    # pylint: disable=import-outside-toplevel
    import importlib.util
    import subprocess  # nosec
    import tempfile

    if importlib.util.find_spec("mypy") is None:
        raise ImportError("Stubs need mypy, run: pip install markmodule[stubs]")

    with tempfile.TemporaryDirectory() as temp_dir:
        code_file = os.path.join(temp_dir, "code.py")
        with open(code_file, "w", encoding="utf-8") as file:
            file.write(code_string)

        process = subprocess.run(  # nosec
            # mypy is compiled, so -m mypy.stubgen does not work.
            [sys.executable, "-c", "from mypy.stubgen import main; main()", "-o", "out", "code.py"],
            cwd=temp_dir,
            capture_output=True,
            text=True,
            check=False,
        )
        if process.returncode != 0:
            raise TypeError(f"mypy stubgen error message: {process.stdout}{process.stderr}")

        with open(os.path.join(temp_dir, "out", "code.pyi"), encoding="utf-8") as file:
            return file.read()
