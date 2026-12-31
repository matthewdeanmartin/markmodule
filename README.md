# markmodule

[Product page](https://matthewdeanmartin.github.io/markmodule/)

Import python from markdown files.

[![tests](https://github.com/matthewdeanmartin/markmodule/actions/workflows/build.yml/badge.svg)
](https://github.com/matthewdeanmartin/markmodule/actions/workflows/tests.yml)
[![pre-commit.ci status](https://results.pre-commit.ci/badge/github/matthewdeanmartin/markmodule/main.svg)
](https://results.pre-commit.ci/latest/github/matthewdeanmartin/markmodule/main)
[![Downloads](https://img.shields.io/pypi/dm/markmodule)](https://pypistats.org/packages/markmodule)
[![Python Version](https://img.shields.io/pypi/pyversions/markmodule)
![Release](https://img.shields.io/pypi/v/markmodule)
](https://pypi.org/project/markmodule/)


This is a party trick. Markdown is a middle area between jupyter notebooks and .py files.

Importing or running a document executes its code. Only do it with markdown you trust.

## Usage

In a file named `hello_module.py.md` define a function. I'm escaping the fence, use a real three-tick fence.

```markdown
Here is a function

``(`)python
def hello() -> str:
    return "Hello"
``(`) 
```

Only `.py.md` files can be imported. A plain `.md` can't, or `import README` would run every example in your readme.

Import using the usual syntax. The finder has to go first in `sys.meta_path` for packages (`__init__.py.md`) to work.

```python
import sys
import markmodule
sys.meta_path.insert(0, markmodule.MdFinder())
import hello_module
print(hello_module.hello())
```

Import with path to file.
```python
import markmodule
markmodule.import_md("hello_module.py.md")
import hello_module
print(hello_module.hello())
```

Tracebacks, debuggers and `inspect.getsource` show the right line of the markdown file.

### Which blocks count

Fences marked `python`, `python3` or `py`. Add `no-import` to leave one out, for example code that shouldn't run:

```markdown
``(`)python no-import
launch_missiles()
``(`)
```

### Type stubs

`generate_side_by_side_pyi` writes a `.pyi` file next to the markdown, so that type hints work in IDEs. It uses mypy:
`pip install markmodule[stubs]`.

```python
import markmodule
markmodule.generate_side_by_side_pyi("hello_module")
```

### Run a markdown file

Start any `.md` file with this heading, which python reads as an encoding:

```markdown
# coding: markdown
```

Then `python file.md` runs it. This works because installing markmodule adds a `.pth` file that registers the encoding
each time python starts.

## Markdown is a hammer, everything is a nail

You can use markdown:

- as a place to put module code, [markmodule](https://pypi.org/project/markmodule), this library

The do-everything-with-markdown ecosystem is surprisingly robust.
- as a Makefile alternative, [mask](https://github.com/jacobdeichert/mask)
- as a place to put scripts, eg python's [markdown-exec](https://pypi.org/project/markdown-exec/), or ruby's [markdown_exec](https://github.com/fareedst/markdown_exec)
- as a place to put unit tests, [pytest-markdown-docs](https://pypi.org/project/pytest-markdown-docs/),  [pytest-codeblocks](https://pypi.org/project/pytest_codeblocks/), and [pytest-markdown](https://pypi.org/project/pytest-markdown/)
- as a string template, [proof-of-concept gist](https://gist.github.com/facelessuser/53fa4d93f27c252fda813b5e0ba7325c)


## Change Log

- 0.1.0 - Basic idea.
- 0.2.0 - Updates to readme
- 0.3.0 - Generates pyi and you can use `import` syntax

See [CHANGELOG.md](https://github.com/matthewdeanmartin/markmodule/blob/main/CHANGELOG.md) for the rest.

## Documentation

- [Contributing](https://github.com/matthewdeanmartin/markmodule/blob/main/docs/contributing.md)
- [TODO](https://github.com/matthewdeanmartin/markmodule/blob/main/docs/TODO.md)
- [Related StackOverflow Links](https://github.com/matthewdeanmartin/markmodule/blob/main/docs/stackoverflow.md)

## Project Links

- [GitHub](https://github.com/matthewdeanmartin/markmodule)
- [PyPI](https://pypi.org/project/markmodule/)
- [Bug Tracker](https://github.com/matthewdeanmartin/markmodule/issues)
- [Change Log](https://github.com/matthewdeanmartin/markmodule/blob/main/CHANGELOG.md)
