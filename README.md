# djlint-rs-pre-commit

[![Test](https://github.com/marcsanz-dev/djlint-rs-pre-commit/actions/workflows/test.yml/badge.svg)](https://github.com/marcsanz-dev/djlint-rs-pre-commit/actions/workflows/test.yml)

[pre-commit](https://pre-commit.com/) hooks for
[djlint-rs](https://github.com/marcsanz-dev/djlint-rs), a fast drop-in
replacement for [djLint](https://github.com/djlint/djLint), the HTML template
linter and formatter.

They install djlint-rs from [PyPI](https://pypi.org/project/djlint-rs/), already
built, so you don't need Rust or a C compiler. That is why they are in a
repository of their own: pre-commit builds the main one from source.

## Use

Add this to `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/marcsanz-dev/djlint-rs-pre-commit
    rev: v0.1.2
    hooks:
      - id: djlint-rs-reformat-django
      - id: djlint-rs-django
```

The first hook formats and the second one lints. There is a pair for each of
these, and `djlint-rs-reformat` and `djlint-rs` for no profile:

`django` · `jinja` · `nunjucks` · `handlebars` · `liquid` · `golang` · `tera` ·
`askama` · `mako`

Settings are read from your project, as djLint does. The
[documentation](https://marcsanz-dev.github.io/djlint-rs/) has them all.

## Coming from djLint

Change `repo` and `rev`, and add `-rs` to the hooks: `djlint-django` is
`djlint-rs-django`. [What to know before
switching](https://marcsanz-dev.github.io/djlint-rs/switching/).

## Versions

`v0.1.1` here installs djlint-rs 0.1.1. A new release of djlint-rs gets its tag
here within a day, and `pre-commit autoupdate` finds it.

Something wrong? Tell the [main
repository](https://github.com/marcsanz-dev/djlint-rs/issues).

## License

GPL-3.0-or-later, as djlint-rs and djLint.
