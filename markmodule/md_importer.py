"""
Import .py.md files.

Danger! Importing a document executes its code. Only import markdown you trust.

Usage
sys.meta_path.insert(0, MdFinder())
"""

from __future__ import annotations

import importlib.abc
import importlib.machinery
import importlib.util
import os
import sys
import types

from markmodule.extract import markdown_to_python

# Not plain .md, or else `import README` would run the examples in the readme.
SUFFIX = ".py.md"


# pylint: disable=too-many-ancestors
class MdLoader(importlib.machinery.SourceFileLoader):
    """Python's own source loader, with the prose blanked out before compiling"""

    # pylint: disable=arguments-differ
    def source_to_code(self, data, path, *args, **kwargs):
        """Compile the python blocks of a markdown file"""
        source = markdown_to_python(bytes(data).decode("utf-8-sig"))
        return super().source_to_code(source, path, *args, **kwargs)


class MdFinder(importlib.abc.MetaPathFinder):
    """
    Allow for import syntax to work.

    Goes first in sys.meta_path, otherwise python takes a folder with an
    `__init__.py.md` for a namespace package. It searches for .py files as well, and
    leaves the import to python when one of those comes first.
    """

    def __init__(self):
        self.finders = {}

    def invalidate_caches(self):
        """Forget the folder listings, called by importlib.invalidate_caches()"""
        self.finders.clear()

    # pylint: disable=unused-argument
    def find_spec(self, fullname, path, target=None):
        """Find a markdown file and load it as a module"""
        for entry in sys.path if path is None else path:
            if not isinstance(entry, str):
                continue
            folder = os.path.abspath(entry)
            if folder not in self.finders:
                self.finders[folder] = importlib.machinery.FileFinder(
                    folder,
                    (importlib.machinery.ExtensionFileLoader, importlib.machinery.EXTENSION_SUFFIXES),
                    (importlib.machinery.SourceFileLoader, importlib.machinery.SOURCE_SUFFIXES),
                    (importlib.machinery.SourcelessFileLoader, importlib.machinery.BYTECODE_SUFFIXES),
                    (MdLoader, [SUFFIX]),
                )
            spec = self.finders[folder].find_spec(fullname)
            if spec and spec.loader:
                return spec if isinstance(spec.loader, MdLoader) else None
        return None


def import_md(name: str) -> types.ModuleType:
    """Import a markdown file by path. The .py.md at the end is optional."""
    path = os.path.abspath(name)
    if not path.endswith(SUFFIX):
        if path.endswith(".md"):
            raise ValueError(f"Only {SUFFIX} files can be imported, rename {name}")
        path += SUFFIX
    module_name = os.path.basename(path)[: -len(SUFFIX)]
    spec = importlib.util.spec_from_file_location(module_name, path, loader=MdLoader(module_name, path))
    if spec is None or spec.loader is None:
        raise ImportError(f"Can't import {name}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.modules.pop(module_name, None)
        raise
    return module


def import_code_string(code_string: str, module_name: str) -> types.ModuleType:
    """Import a string of python code as a module."""
    module = types.ModuleType(module_name)
    # pylint: disable=exec-used
    exec(code_string, module.__dict__)  # nosec
    sys.modules[module_name] = module
    return module
