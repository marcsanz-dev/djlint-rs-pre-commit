"""Try the hooks of the last commit as a project would, in a new repository."""

import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
BEFORE = '<h1 >Title</h1>\n<img src="logo.png">\n'
AFTER = '<h1>Title</h1>\n<img src="logo.png">\n'
# Hooks that look at files other than .html.
SUFFIXES = {"jinja": "jinja", "nunjucks": "njk", "handlebars": "hbs", "golang": "gotmpl"}


def run(*command, cwd):
    result = subprocess.run(command, cwd=cwd, capture_output=True, encoding="utf-8")
    return result.returncode, result.stdout + result.stderr


def check(condition, message, output):
    if not condition:
        raise SystemExit(f"{message}\n{output}")


def main():
    hooks = re.findall(r"^- id: (\S+)", (ROOT / ".pre-commit-hooks.yaml").read_text(), re.M)
    commit = run("git", "rev-parse", "HEAD", cwd=ROOT)[1].strip()

    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        config = f"repos:\n  - repo: {ROOT.as_uri()}\n    rev: {commit}\n    hooks:\n"
        config += "".join(f"      - id: {hook}\n" for hook in hooks)
        (folder / ".pre-commit-config.yaml").write_text(config)
        run("git", "init", cwd=folder)

        for hook in hooks:
            file = folder / f"page.{SUFFIXES.get(hook.split('-')[-1], 'html')}"
            file.write_text(BEFORE, newline="\n")
            code, output = run("pre-commit", "run", hook, "--files", file.name, cwd=folder)
            check(code == 1, f"{hook}: exit code {code}, not 1", output)
            if "reformat" in hook:
                check(file.read_text() == AFTER, f"{hook}: {file.read_text()!r}", output)
            else:
                check("H013" in output, f"{hook}: no H013", output)
                check(file.read_text() == BEFORE, f"{hook}: changed the file", output)
            print("ok", hook)

    print(f"{len(hooks)} hooks work")


if __name__ == "__main__":
    main()
