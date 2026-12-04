# MANIFEST

Map of the `arras-energy/arras-generators` repository. Every tracked file
is covered by one row or glob below; check with
`python3 .github/check_manifest.py`. Update this file in the same PR that
adds, moves, or deletes a file.

## Start here

1. `CLAUDE.md` — conventions and working rules
2. `DESIGN.md` — decisions (group 13 keeps its `arras` numbers)
3. `src/generators/__init__.py` — package docs, `load()`, the event handlers
4. `src/generators/_common.py` — shared helpers (the value helpers come from `arras._values`)
5. `src/generators/inverter.py` — the inverter, which posts the outputs to `powerflow` meters

## Task index

- Change a class's properties or behavior: the class module (`src/generators/<class>.py`), its docstring; tests in `src/generators/_test/test_generators_<class>.py`; registration and published properties in `test_generators_module.py`
- Change the outputs posted to `powerflow` parents: `src/generators/inverter.py`, `battery.py`, `windturb_dg.py`, `diesel_dg.py`, and, in `arras-energy/arras`, the `powerflow` meters (decisions 1.2, 13.3, 13.9)
- Change the value helpers (`get_double()`, `set_complex()`, ...): in `arras-energy/arras` (`src/arras/_values.py`; decision 1.1)
- Port a new class: a module per class, registered in `CLASSES` of `src/generators/__init__.py`; `DESIGN.md` group 13 and open question 13
- Port or change an autotest: `src/generators/_test/data/port_autotests.py` and the data `README.md`; `_test/test_generators_autotest.py`; add it to `AUTOTESTS` of the validation if its asserts compare with players
- Re-run the validation: `src/generators/_validate/validate_reference.py`; results in `src/generators/_validate/README.md`
- Update docs: the docstrings (pdoc), `README.md` (its examples are doctests)
- Update the data dictionary after a class, property, or global changes: `python3 .github/datamodel.py` (writes `DATAMODEL.json` and `DATAMODEL.md`; `REFERENCES` in it names the classes each `object` property refers to, `GROUPS` splits the class diagram)
- Release: `pyproject.toml` version; see the eudoxys-package checklist

## Package

| Path | Purpose | Notes |
|---|---|---|
| `src/generators/__init__.py` | package docs, `load()`, `classes()`, the event handlers | pdoc landing page; entry point `generators:load`; tested by `_test/test_generators_module.py` |
| `src/generators/diesel_dg.py` | `DieselDg`: class `diesel_dg` | tested by `_test/test_generators_diesel.py` |
| `src/generators/windturb_dg.py` | `WindturbDg`: class `windturb_dg` | tested by `_test/test_generators_windturb.py` |
| `src/generators/inverter.py` | `Inverter`: class `inverter` | 855 lines; tested by `_test/test_generators_inverter.py` |
| `src/generators/battery.py` | `Battery`: class `battery` | 997 lines; tested by `_test/test_generators_battery.py` |
| `src/generators/solar.py` | `Solar`: class `solar` | tested by `_test/test_generators_solar.py` and `test_generators_reference.py` |
| `src/generators/_common.py` | registration, runner access, messages, catchall messages, object state, C arithmetic, `isa()`; value helpers from `arras._values` | private |

## Tests and validation

| Path | Purpose | Notes |
|---|---|---|
| `src/generators/_test/README.md` | how to run the tests, what each checks | |
| `src/generators/_test/conftest.py` | empty folder, registry reset, `GLPATH` per test; `model()`, `run()`, `errors()`, `warnings()`, `data` fixture; ignores `data/` | |
| `src/generators/_test/test_*.py` | tests | fast, no network; `test_generators_autotest.py` runs the ported autotests; `test_validate_reference.py` runs the validation |
| `src/generators/_test/data/README.md` | provenance of the autotests, players, weather, and references; changes made for `arras` | |
| `src/generators/_test/data/test_*.glm` | gridlabd autotests ported to `arras` (10 files) | written by `port_autotests.py` |
| `src/generators/_test/data/*.player` | gridlabd's asserted values and input players, and the schedule players | gridlabd's or written by `port_autotests.py`; `Yakima_*.player` and `solar_playerval_VA_Out.player` 170 to 250 kB, don't read, use `head` |
| `src/generators/_test/data/Standard_Weather.csv` | CSV weather of the windturbine autotests | wind column divided by 0.44704 |
| `src/generators/_test/data/port_autotests.py` | ports the autotests from a gridlabd checkout | run by hand |
| `src/generators/_test/data/WA-Yakima_Air_Terminal.tmy3` | Yakima TMY3 weather | copy of the `arras-climate` file; 1.7 MB; don't read, use `head` |
| `src/generators/_test/data/reference/*.csv` | gridlabd's solar `Insolation` references | gridlabd-written, copied from `arras-climate`; compared by `test_generators_reference.py` and the validation |
| `src/generators/_validate/README.md` | validation: inputs, procedure, results | |
| `src/generators/_validate/validate_reference.py` | error metrics against gridlabd's solar references and autotest players | run by hand and by `_test/test_validate_reference.py` |

## Repository

| Path | Purpose | Notes |
|---|---|---|
| `README.md` | user overview, installation, examples | examples are doctests |
| `CLAUDE.md` | assistant guidance | |
| `DESIGN.md` | package design and decisions | |
| `MANIFEST.md` | this file | |
| `DATAMODEL.json` | data dictionary: globals, classes, published properties, `object` references | generated by `.github/datamodel.py`; 170 kB, don't read, use `jq` |
| `DATAMODEL.md` | Mermaid class diagrams of the data dictionary | generated by `.github/datamodel.py` |
| `CONTRIBUTING.md` | contributor guide | approved-issue rule |
| `TODO.md` | roadmap | |
| `pyproject.toml` | packaging, entry point, pytest and coverage settings | version here |
| `requirements.txt` | dependencies (`arras`, `arras-climate`, and `arras-powerflow` from GitHub) | |
| `Makefile` | `make docs`, `make test`, `make manifest`, `make datamodel` | |
| `conftest.py` | turns `arras` module installs off in tests | |
| `LICENSE` | MIT | |
| `.gitignore` | | |
| `.gitattributes` | line endings; weather files kept byte for byte | |
| `.github/workflows/validate.yaml` | CI: manifest, data model, pylint, tests, coverage | also weekly; installs `arras-assert`, `arras-climate`, `arras-powerflow`, and `arras-tape` for the autotests |
| `.github/workflows/deploy-pages.yml` | docs and coverage report to GitHub Pages | after Validation on `main` |
| `.github/workflows/approved-issue.yaml` | closes new contributors' PRs without an approved issue | `workflow_run` after the trigger below; runs from `main` |
| `.github/workflows/approved-issue-trigger.yaml` | starts the approved-issue check for each opened, reopened, or edited PR | `pull_request`, read-only, runs no PR code |
| `.github/workflows/assign-issues.yaml` | assigns unassigned issues | |
| `.github/check_manifest.py` | checks this file | |
| `.github/datamodel.py` | writes `DATAMODEL.json` and `DATAMODEL.md` from the registered classes; `--check` reports them out of date | run by hand and by CI (`--check`); only `REFERENCES` and `GROUPS` are module-specific |

## Don't read

`docs/` (generated), `htmlcov/`, `.venv/`, `*.egg-info/`, `DATAMODEL.json`, `src/generators/_test/data/WA-Yakima_Air_Terminal.tmy3` and the large players in full, `src/generators/battery.py` and `inverter.py` in full unless the task is in them.
