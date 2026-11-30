# CLAUDE.md

Guidance for Claude when working in the `arras-energy/arras-generators`
repository. General package conventions are in the `eudoxys-package` skill
([eudoxys/claude](https://github.com/eudoxys/claude)) and in `arras`'s
`DESIGN.md`; this file records only what is specific to this package.

## What this is

The gridlabd `generators` module for the `arras` engine, as its own
distribution (`arras-generators`, top-level package `generators`,
`arras.modules` entry point `generators`). Python 3.12 only, alpha.
Input: models that load `module generators;`, with `solar` arrays
(weather from `climate` objects, static weather, or player values) on
`inverter` objects, `battery` objects on inverters or meters, and
`windturb_dg` and `diesel_dg` objects, on `powerflow` meters; output:
array, inverter, battery, turbine, and engine values in the objects'
properties at each time step of an `arras.runner.Runner` simulation, the
outputs posted to the parent meters, and error and warning lines.
`arras` installs this package on demand when a model loads the module
(`arras` decision 6.17).

- Docs site: https://arras-energy.github.io/arras-generators (pdoc from docstrings)
- Maintainer: David P. Chassin
- No CLI; the `arras` command runs models that use the module.

## Where things are

- `MANIFEST.md`: map of every file, a task index, and what not to read.
  Read it first instead of listing folders.
- `DESIGN.md`: numbered decisions. Group 13 keeps its `arras` numbers
  (13.1 to 13.9), so "decision 13.3" in code means the same here and in
  `arras`. Group 1 is this distribution. Follow the decisions; ask before
  departing from one.

Depends on `arras` (`arras-energy/arras`): the public modules
`arras.module`, `oclass`, `runner`, `exceptions`, `exitcodes`, the
private `arras._values` (property value helpers) kept for the module
packages. For objects of `powerflow` classes it uses
`powerflow._common.isa()` from `arras-powerflow`
(`arras-energy/arras-powerflow`), which `arras` installs for the models
that load `powerflow`.

## Core conventions

- One module per class (`solar.py`, `inverter.py`, ...), each with one
  public class whose `NAME` is the gridlabd class name; registration,
  messages, state, flags, and C arithmetic in `_common.py`.
- `generators._common` imports the value helpers from `arras._values`;
  don't copy them here: `arras`'s other module packages use the same code.
- Behavior comes from the class event handlers `python:generators.EVENT`
  (13.2), which dispatch on the object's class; C++ members that are not
  published live in a per-model object state (`_common.object_state()`),
  not in the model.
- Objects move their own clock after the bottom-up pass, as gridlabd's
  `sync_solar()` and `sync_inverter()` do (13.4).
- Outputs are posted to the parent meter by adding to its accumulators in
  the bottom-up pass and removing them in the post-top-down pass, with 17
  significant digits (13.3); `diesel_dg` assigns `current_X` (13.9).
- Behavior is reproduced against gridlabd, with its arithmetic where it
  changes results (13.5); fixes are listed (13.7). A change in a value is a
  difference from gridlabd: list it in the module docstring's numbered
  "Differences from gridlabd", and re-run the validation.
- Errors raise `GeneratorsError` (an `arras.exceptions.ArrasException`);
  gridlabd's messages, including the `INIT_CATCHALL()` and
  `SYNC_CATCHALL()` wrappers, are reproduced word for word (13.2).
- Modes not ported fail at init with a message that names them (13.6);
  don't make them silently do nothing.

## Build, test, docs

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install --upgrade pip && pip install -e . pytest pytest-cov
pip install --no-deps "arras-assert @ git+https://github.com/arras-energy/arras-assert" \
    "arras-climate @ git+https://github.com/arras-energy/arras-climate" \
    "arras-powerflow @ git+https://github.com/arras-energy/arras-powerflow" \
    "arras-tape @ git+https://github.com/arras-energy/arras-tape"
pytest --cov
python3 src/generators/_validate/validate_reference.py
python3 .github/check_manifest.py
make docs
```

`pip install -e .` installs `arras` from its `main` unless one is
installed, and replaces an editable `arras` with `main` when it resolves
the requirement anew; to test against an `arras` working copy, install it
first (`pip install -e ../arras`) and then this package with
`pip install --no-deps -e .`. Tests take about 80 seconds (about 40 of
them the validation test, which runs the autotests again; the year-long
`test_solar_climate_default_playerval` takes 12 seconds each time), need
no network, and turn `arras` module installs off (`conftest.py`). The
validation takes about 40 seconds. CI installs non-editable and also runs
weekly, because `arras` `main` changes without a push here.

## Known rough edges (don't "fix" silently; mention or ask)

- Five of gridlabd's twelve classes are ported; the order of the rest is
  open question 13. The inverter modes of 13.6 and deltamode are not
  ported.
- A child meter measures its parent node's whole load
  (arras-energy/arras-powerflow#1), so the four-quadrant autotests connect
  their meter with a link; `test_fqm_constant_pq` is not ported because
  its feeder does not converge in `powerflow`'s NR
  (arras-energy/arras-powerflow#2). Both are `powerflow` defects, to be
  fixed in `arras-powerflow`.
- gridlabd quirks kept on purpose (13.5): complex comparisons by
  magnitude, `TWO_PULSE` as `PWM`, the static-weather cosine of degrees,
  `wind_speed` units, `P_Out` in watts, unit loss factors.
- The ported autotests are changed for `arras` (IANA zones, `starttime`,
  players for schedules, names, the linked meter, the windturbine CSV wind
  speeds divided by 0.44704); the list is in
  `src/generators/_test/data/README.md`.
- The validation turns the copied autotests' asserts off and records at
  an interval, because its recorders add time steps between the players'
  times (decision 1.6); keep that if the validation is changed.
- `src/generators/_test/data/WA-Yakima_Air_Terminal.tmy3` is a copy of
  the file in `arras-climate`, `arras-residential`, and
  `arras-commercial`; update the copies together.

## Working rules

- Don't commit generated output (`docs/`, `htmlcov/`, `.coverage`, files
  the tests write).
- `src/generators/_test/data/` is curated: ported gridlabd autotests,
  gridlabd players and references, with the changes and provenance in its
  README; the ported autotests and the schedule players are written by
  `port_autotests.py`.
- When a class, property, or output changes: update the module docstring
  and its example output, the package docstring, the README, `DESIGN.md`,
  and, if values move, the validation results in `_validate/README.md`.
- Update `MANIFEST.md` when adding, moving, or deleting files.
- A change that needs a change in `arras` (the value helpers) goes to
  `arras` first, and one that needs a change in `powerflow` (its meter
  accumulators or `isa()`) goes to `arras-powerflow` first; this
  repository's CI uses `arras` `main` and `arras-powerflow` `main`.
