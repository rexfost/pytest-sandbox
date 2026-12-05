# pytest-sandbox

Scratch repo I use to keep pytest patterns straight. Nothing in here is production code, it is a handful of small modules with tests attached so I can copy from them when I forget how something works.

[![ci](https://github.com/rexfost/pytest-sandbox/actions/workflows/ci.yml/badge.svg)](https://github.com/rexfost/pytest-sandbox/actions/workflows/ci.yml)

## Running it

```
python -m venv .venv
. .venv/bin/activate      # windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

Or just `make test` / `make cov` if make is around.

## GUI

`gui/app.py` is a small tkinter window around the same modules: calc, text helpers, an inventory list, and a Checks tab that runs the same assertions without pytest.

```
python gui/app.py
```

Building the standalone exe on Windows:

```
pip install -e ".[build]"
powershell -ExecutionPolicy Bypass -File gui/build.ps1
```

That drops `dist\sandbox-gui.exe` (onefile, roughly 12 MB). There is a copy attached to the `v0.1.0` tag.

## What is in here

- `calc.py` - add/divide/mean, mostly an excuse to try `pytest.approx` and `pytest.raises`
- `text.py` - slugify/truncate, parametrized with ids
- `inventory.py` - thin Counter wrapper, uses a fixture and a temp-file round trip
- `settings.py` - env lookups tested with `monkeypatch`

Coverage is not really the point, but `pytest --cov` works.

## TODO

- [ ] replace the slow marker test with something that actually needs the marker
- [ ] try `pytest-randomly` and see if anything here is order dependent
- [ ] add a fixture with teardown that is not just a temp file

## Notes

Python 3.10 or newer. No runtime dependencies, pytest and pytest-cov are in the dev extra. CI runs 3.10, 3.11 and 3.12 with `-m "not slow"`.