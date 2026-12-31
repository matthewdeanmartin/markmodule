"""
Import your .py.md files as if they were .py files.
"""

from markmodule.execute_md import register
from markmodule.extract import markdown_to_python
from markmodule.generate_pyi import generate_side_by_side_pyi
from markmodule.md_importer import MdFinder, import_code_string, import_md

__all__ = [
    "MdFinder",
    "generate_side_by_side_pyi",
    "import_code_string",
    "import_md",
    "markdown_to_python",
    "register",
]
