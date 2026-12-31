# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-31
### Added
- `python file.md` runs a markdown file that starts with the heading `# coding: markdown`
- Python 3.15 support.
- Packages: a folder with an `__init__.py.md` can be imported
- `no-import` after the language of a fence leaves that block out
- `python3` and `py` fences, fences with attributes, and fences inside lists are now imported
- `import_md` and `import_code_string` return the module

### Changed
- Breaking: only `.py.md` files can be imported. Rename `foo.md` to `foo.py.md`. Before, `import README` would run the code in a readme.
- Breaking: `generate_side_by_side_pyi` needs mypy from the new `stubs` extra, `pip install markmodule[stubs]`
- `MdFinder` should go first in `sys.meta_path`, not last. Packages need it.
- Type stubs are written next to the markdown file, not to the current folder

### Removed
- The mistune and mypy dependencies. There are none left.
- Breaking: the `string_loader`, `class_source` and `import_string` modules. `import_md` and `import_code_string` are still in `markmodule`.

### Fixed
- Tracebacks, `inspect.getsource` and `__file__` point at the markdown file and the right line
- Generating a type stub no longer writes to, and deletes, `out` in the current folder

## [0.3.0] - 2023-06-18
### Added
- Markdown module importer (md_importer) allowing Python to import .md files as modules
- String-based module loader (string_loader) for dynamic module creation
- Stub file generator (generate_pyi) for producing .pyi type hint files from modules

## [0.2.0] - 2023-06-18
### Changed
- Documentation updates

## [0.1.0] - 2023-06-18
### Added
- Basic idea with basics in place

[1.0.0]: https://github.com/matthewdeanmartin/markmodule/compare/v0.3.0...v1.0.0
[0.3.0]: https://github.com/matthewdeanmartin/markmodule/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/matthewdeanmartin/markmodule/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/matthewdeanmartin/markmodule/releases/tag/v0.1.0
