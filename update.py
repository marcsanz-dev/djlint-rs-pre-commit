"""Move this repository to the latest djlint-rs on PyPI.

Changes the version in pyproject.toml and README.md, and takes the hooks from
the same version of the main repository. Prints the version when it is new.
"""

import json
import re
from pathlib import Path
from urllib.request import urlopen

PYPI = "https://pypi.org/pypi/djlint-rs/json"
HOOKS = "https://raw.githubusercontent.com/marcsanz-dev/djlint-rs/v{}/.pre-commit-hooks.yaml"
HEADER = "# Written by update.py from the hooks of djlint-rs: change those, not these.\n\n"

ROOT = Path(__file__).parent


def fetch(url):
    with urlopen(url, timeout=30) as response:
        return response.read().decode()


def replace(name, pattern, new):
    path = ROOT / name
    text, count = re.subn(pattern, new, path.read_text(encoding="utf-8"))
    if not count:
        raise SystemExit(f"{name}: nothing matches {pattern}")
    path.write_text(text, encoding="utf-8", newline="\n")


def main():
    version = json.loads(fetch(PYPI))["info"]["version"]
    if f'"djlint-rs=={version}"' in (ROOT / "pyproject.toml").read_text(encoding="utf-8"):
        return

    # There, pre-commit builds the program from source. Here, it installs it.
    hooks = fetch(HOOKS.format(version)).replace("language: rust", "language: python")
    if "language: python" not in hooks:
        raise SystemExit("the hooks of djlint-rs no longer say `language: rust`")

    replace("pyproject.toml", r'"djlint-rs==[^"]+"', f'"djlint-rs=={version}"')
    replace("README.md", r"rev: v\S+", f"rev: v{version}")
    (ROOT / ".pre-commit-hooks.yaml").write_text(HEADER + hooks, encoding="utf-8", newline="\n")
    print(version)


if __name__ == "__main__":
    main()
