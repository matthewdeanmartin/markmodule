import platform

import markmodule

print(
    "{} {}; markmodule {}".format(
        platform.python_implementation(),
        platform.python_version(),
        markmodule.__file__,
    )
)
