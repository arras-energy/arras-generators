# arras-energy/arras-generators — package design (draft 2)

Status: decisions 13.1 to 13.9 agreed for the `generators` package in
`arras-energy/arras` (arras-energy/arras#62, #66), 2026-11-27/28, and
moved here with the package (arras-energy/arras#101,
arras-energy/arras#102); package decisions (group 1) recorded
2026-11-28.
1.2 and 1.3 edited for `arras` decision 1.17 rescinded: `arras-climate` and `arras-powerflow` are dependencies (arras-energy/arras#132), 2026-12-03.

## Purpose

`arras-generators` is the gridlabd `generators` module for the `arras`
engine of Arras Energy (HiPAS GridLAB-D), as a distribution of its own. It
provides the top-level package `generators`, which registers five of the
twelve classes of gridlabd's `module/generators` (`diesel_dg`,
`windturb_dg`, `inverter`, `battery`, `solar`, in gridlabd's relative
order) and the `generators::` globals when a model loads the module
(`module generators;`), and gives their objects the behavior of
gridlabd's module in event mode in `arras.runner.Runner` simulations:
photovoltaic arrays driven by `arras-climate`'s `climate` objects or by
player values; inverters (legacy `CONSTANT_PF` types, four-quadrant
`CONSTANT_PF` and `CONSTANT_PQ` modes, single-point and multipoint
efficiency) that post their output to `powerflow` meters; batteries
(the internal model under an inverter and the legacy model on a meter);
wind turbines; and diesel generators.

Excluded: the `arras` engine itself (models, classes, units, folders, the
runner), which is in
[arras-energy/arras](https://github.com/arras-energy/arras), with the
property value helpers (`arras._values`, `arras` decision 1.18) that the
other module packages use too; the `powerflow` meters that the objects
post to, and `powerflow._common.isa()` (`powerflow`, in
[arras-energy/arras-powerflow](https://github.com/arras-energy/arras-powerflow));
and the weather (`climate`, in
[arras-energy/arras-climate](https://github.com/arras-energy/arras-climate)).
Not modeled yet: the classes `power_electronics`, `energy_storage`,
`dc_dc_converter`, `rectifier`, `microturbine`, `central_dg_control`, and
`controller_dg`; the inverter modes of 13.6; and deltamode (open question
13).

Reference version: gridlabd `master` at 076e78a (2026-08-16). Every
"Differences from gridlabd" section in the module docstrings is stated
against that commit.

## Decisions settled

Decisions are numbered `MAJOR.MINOR`, as in `arras`. Group 13 keeps the
numbers it had in `arras/DESIGN.md`, so citations of "decision 13.3" in
the code and documentation of both repositories name the same decision;
group 1 holds the decisions about this distribution. Numbers are
permanent: a new decision takes the next minor number in its group, and a
reversed decision is edited in place with the date noted rather than
deleted. The package docstrings cite `arras` decisions as "`arras`
decision N", and those of other module distributions by the distribution's
name (`arras-climate` decision 9.9).

### 1. Package

| # | Decision |
|---|---|
| 1.1 | The distribution `arras-generators`, in the repository `arras-energy/arras-generators`, holds the top-level package `generators` in `src/generators/` and registers it as the `arras.modules` entry point `generators = "generators:load"` (`arras` decisions 1.13, 1.14). It depends on `arras` only (`arras @ git+https://github.com/arras-energy/arras`, in `requirements.txt`); it uses no third-party package directly. Besides the public `arras` modules (`exceptions`, `exitcodes`, `module`, `oclass`, `runner`; models come to it as the `arras.model.Model` arguments of `load()` and the handlers), it imports one private module that `arras` keeps for the module packages: `arras._values` (the property value helpers, `arras` decision 1.18). |
| 1.2 | `arras` installs the distribution when a model loads `generators` and no installed package provides it (`arras.model.install_module()`, `arras` decision 6.17); users may install it ahead of time with `pip`. Nothing in this package installs other packages. `arras` does not import this package, and no `arras` package imports it. The classes couple to `powerflow` (`arras-powerflow`) through the model: inverters, batteries, and wind turbines add to their parent meter's `current_X`, `current_12`, `prerotated_current_X`, `power_X`, or `power_12` and remove what they added (13.3, 13.9), a `diesel_dg` assigns its parent's `current_X` (13.9), the objects read the parents' voltages and `service_status`, and `generators._common.isa()` asks `powerflow._common.isa()` about objects of `powerflow` classes, importing it only for those objects. A change to those properties or to that function goes with a change here. The package imports `powerflow` (`arras-powerflow`) for objects of `powerflow` classes and `climate` (`arras-climate`) for models that have climate objects, so both are dependencies, listed in `requirements.txt` (`arras-powerflow` brings `arras-pypower`, numpy, and scipy); `pip` and `arras` (`install_module()`, `arras` decision 6.17) install them with this package. (edited 2026-12-03: they were not dependencies under `arras` decision 1.17, rescinded by arras-energy/arras#132) The helpers this package shares with `arras`'s packages are in `arras` (1.1), so a change to them is made there. |
| 1.3 | Tests are fast and self-contained: no network, no credentials, no gridlabd install; the suite finishes in about 80 seconds (about 40 of them the validation test, which runs the ported autotests again). The repository `conftest.py` turns `arras` module installs off. Coverage is reported but has no threshold. The README examples and the module docstring examples run as doctests. The ported autotests load `module assert;`, `module climate;`, `module powerflow;`, and `module tape;`, so `arras-assert`, `arras-climate`, `arras-powerflow`, and `arras-tape` are test dependencies; `arras-climate` and `arras-powerflow` are also dependencies, listed in `requirements.txt` (1.2, arras-energy/arras#132), and the others are not; CI installs them with `--no-deps` except `arras-powerflow`, which is installed with its dependencies (`numpy`, `scipy`, `arras-pypower`), which `arras` no longer provides (arras-energy/arras#131). (Edited 2026-12-03: `arras-powerflow` with its dependencies.) |
| 1.4 | Python 3.12 only (`requires-python = "== 3.12.*"`), as `arras`. CI pins `ubuntu-24.04` and Python 3.12, installs the package non-editable (with `arras` from its `main`), checks `MANIFEST.md`, runs pylint (informational) and the tests with coverage, and runs weekly as well, because `arras` changes without a push here. |
| 1.5 | Documentation is pdoc from the docstrings, published with the coverage report at https://arras-energy.github.io/arras-generators after Validation passes on `main`. The docstring style is `arras`'s (decision 1.7 there): Syntax, a spec-style Description, Examples with real output, Caveats, Differences from gridlabd, References. `__all__` in `generators/__init__.py` lists every class and its module, so each has a page; a test checks it. (Edited 2026-11-28: `__all__` had only `Inverter` and `Solar` and no modules, as in `arras`, so `battery`, `windturb_dg`, `diesel_dg`, and the class pages were not published.) |
| 1.6 | Validation compares the package's results with references that gridlabd produced (`src/generators/_validate/validate_reference.py`): the `Insolation` that gridlabd `solar` objects recorded every 15 minutes for two days with the Yakima weather (three tilt models and orientations), within the relative 1e-5 (absolute 1e-6) of the reference test; and, for each `complex_assert` and `double_assert` of the ported autotests that compares with a gridlabd player, the asserted property at every player time, within the assert's own `within`, compared as the assert compares it. The asserted property is recorded at an interval that falls on every player time, and the copied assert is turned off (`status ASSERT_NONE`), since the recorder adds time steps between the player's times. The results are recorded in `src/generators/_validate/README.md`, and a test runs every case, so a value that moves outside its tolerance shows up as a test failure. There is no threshold other than these tolerances. |
| 1.7 | The package moved from `arras` (`src/generators/` at `arras` commit 904da6d, 2026-11-28, arras-energy/arras#101) without its git history, which stays in `arras`. The code moved unchanged (`__all__` was completed afterwards, 1.5), except the citations of `arras` decisions in `_common.py` and `windturb_dg.py`, and of the `climate` decision in `_test/data/port_autotests.py`, which now name `arras` and `arras-climate`. The test data moved with the package, including the Yakima TMY3 weather file and the solar reference files copied from `arras-climate` (provenance in `src/generators/_test/data/README.md`); the README doctest of `_test/test_generators_module.py`, the validation, and its test are new. No open `arras` issue is specific to the package: the two that its autotests work around (arras-energy/arras-powerflow#1, #72) are defects of `powerflow`, which stays in `arras`, so they stay there. |
| 1.8 | The data dictionary of the module's classes is generated, not written: `.github/datamodel.py` loads the module named by the `arras.modules` entry point into an empty `arras.model.Model` and writes `DATAMODEL.json` (the module globals and, for each class in registration order, its parent, Python class, summary from its module docstring, pass configuration, TRL, event handlers, and published properties with type, unit, keywords, access, flags, default, description, and, for `object` properties, the classes referred to) and `DATAMODEL.md` (Mermaid class diagrams: an overview of inheritance and references, then the classes with their properties, split by `GROUPS` when a diagram would exceed Mermaid's default 50,000-character limit). gridlabd does not publish the class an `object` property refers to, so `REFERENCES` in the script lists it for every `object` property (`module:class` for another module's class, an empty list for any object); the script fails when an `object` property has no entry, an entry names no `object` property, or a diagram is too large. A default under the user's home folder is written with `~`, so that the files do not depend on the machine that writes them. CI runs it with `--check`, which fails when either file differs from what the script writes, so a class change is merged with its data dictionary. Only `REFERENCES` and `GROUPS` are specific to a module; the rest of the script is the same in every module repository (arras-energy/arras-generators#4, from arras-energy/arras-module-template#1). |

### 13. The `generators` module

Inside this group, numbers of other groups are decisions of `arras` (or
of the distribution that group moved to), as they were when the group was
written; they are written "`arras` decision N" below. No decision was
changed by the move (1.7); the paths `src/generators/...` are the same in
both repositories.

| # | Decision |
|---|---|
| 13.1 | The package reproduces gridlabd's `module/generators` class by class. The first step (2026-11-27) has the classes a photovoltaic system needs in event mode, `inverter` and `solar`, registered in that order; the second step (2026-11-28, 13.9) adds `diesel_dg`, `windturb_dg`, and `battery`, and the five are registered in gridlabd's relative order (`diesel_dg`, `windturb_dg`, `inverter`, `battery`, `solar`; gridlabd registers twelve; listed under Differences from gridlabd, `arras` decision 1.4), with the published property names, types, units, keywords (reverse publication order, `arras-assert` decision 8.1), the defaults that the C++ `create()` functions set, descriptions, `PC_PRETOPDOWN|PC_BOTTOMUP|PC_POSTTOPDOWN|PC_AUTOLOCK`, and `TRL_PROOF`; and the module globals of `init.cpp` (`generators::message_flags`, `enable_subsecond_models`, `deltamode_timestep`). One module per class, private helpers in `_common.py`. Every published property is published, deltamode ones included, so that models that set them load. |
| 13.2 | Each class has `on_init`, `on_presync`, `on_sync`, and `on_postsync` handlers `python:generators.EVENT`, which dispatch on the object's class. A `GL_THROW()` or `throw` in the C++ `init()` or a sync function becomes the message of `INIT_CATCHALL()` or `SYNC_CATCHALL()` (`init_CLASS(obj=ID;NAME): message`) and fails the object (`False`, `TS_INVALID`). The state that the C++ objects keep in unpublished members is kept per model and object name. An object waits (init result 2) for a generators parent or a climate `weather` object that has not been initialized; objects of other packages count as initialized. |
| 13.3 | An inverter posts its output to its parent meter's accumulators the way gridlabd does it, by adding to the property values: currents (`current_A` ... `current_C`, or `current_12`) for the legacy types, powers (`power_A` ... `power_C`, or `power_12`) for four-quadrant, in the bottom-up pass, and removes them in the post-top-down pass. The `powerflow` module solves the network in its module `sync` solver after the objects' bottom-up pass (`arras-powerflow` decision 12.5), so each solution includes the outputs, as gridlabd's NR solver does when the swing node synchronizes; the values are written with 17 significant digits, so the parent's accumulators return to their values after each pass to the last bit that double arithmetic keeps. A `solar` object writes its output voltage and current to its inverter's `V_In` and `I_In`. |
| 13.4 | gridlabd's `sync_solar()` and `sync_inverter()` set the object's clock after the bottom-up pass (`clockpass`), not at the commit; the clock that the classes read as `t0` is kept in the object state and moved the same way, so `solar`'s `FLATPLATE` temperature history skips the second time step and, with more than one pass in a time step, uses the current temperature instead of an average, as in gridlabd. |
| 13.5 | gridlabd's arithmetic is kept where it changes results: a `complex` compared with a number compares its magnitude (`source/complex.h`), so a four-quadrant output's sign test and the multipoint thresholds use magnitudes; `TWO_PULSE` has the value of an unset type and becomes `PWM`; the static-weather insolation takes the cosine of the tilt angle in degrees as radians; `solar`'s `wind_speed` (mph) holds the climate's m/s value, which `FLATPLATE` converts from mph; `P_Out` (kW) holds watts; the battery power term (`power_A` ... `power_C`) is added to the four-quadrant efficiency-weighted input; C division and `acos()` give infinities and NaN. The base class losses of `power_electronics` are placeholders that return 0 in gridlabd, so the loss factors are 1. |
| 13.6 | Not ported in this step, each failing at init with a message that names it: the four-quadrant modes `VOLT_VAR`, `VOLT_VAR_FREQ_PWR`, `LOAD_FOLLOWING`, `GROUP_LOAD_FOLLOWING`, and `VOLTAGE_SOURCE`, power-factor regulation (`pf_reg`), the IEEE 1547 checks, and deltamode with `generators::enable_subsecond_models` (an object with the `DELTAMODE` flag gets gridlabd's warnings otherwise). The legacy `CONSTANT_PQ`, `CONSTANT_V`, and `SUPPLY_DRIVEN` modes throw in the bottom-up pass, as in gridlabd ("not supported at this time"). The other classes are to follow (open question 13). |
| 13.7 | Fixed or defined and listed (`arras` decision 1.4): `VSI_Rfilter` and `VSI_Xfilter` are separate values (gridlabd publishes the `double` members as `complex`, so they overlap); a parent is in service unless its `service_status` is `OUT_OF_SERVICE` (gridlabd compares the stored value with 1, and `arras`'s `triplex_meter` keywords give `IN_SERVICE` another value); an `OFFLINE` legacy inverter clears the currents it posted (gridlabd keeps subtracting them from the parent at every pass). |
| 13.8 | The gridlabd autotests that use these classes and the Yakima weather file (in `src/generators/_test/data/`, found through `GLPATH`) are ported to `src/generators/_test/data/` by `port_autotests.py`, with the schedules replaced by players and the four-quadrant tests' `const_pq_meter` connected by a link instead of being a child of node 645, since `powerflow` meters measure the current through the links of their top node (see Known issues). `solar` is also checked against the `Insolation` that gridlabd `solar` objects recorded for the climate reference files (`src/generators/_test/data/reference/`, made with a gridlabd build of master 076e78a). (Edited 2026-11-28, arras-energy/arras#93: the weather and reference files were in `src/climate/_test/data/`; they are copied from `arras-climate`, `arras` decision 1.17.) |
| 13.9 | The second step ports `battery` (50 properties), `windturb_dg` (65), and `diesel_dg` (282), with the same registration, handlers, and quirks as 13.1 to 13.5. `battery` has the internal model (parent an inverter: the state of charge follows the inverter's DC power with the Li-ion or lead-acid voltage curve, and is written to the inverter's `battery_soc`) and the legacy model (parent a three-phase meter, a triplex meter, an inverter, or none: `CONSTANT_PQ`, `POWER_DRIVEN`, the split-phase hybrid and temperature modes, and the `CONSTANT_V` energy model), posting currents as in 13.3; a negative initial `Energy` is drawn with Python's `random.gauss`. `windturb_dg` has the turbine presets, the air density and wind adjustment, the Cp curves (general, Vestas V82 table, calculated), induction and synchronous generators in `CONSTANTE`, `CONSTANTP`, and `CONSTANTPQ`, and a climate object or static weather; its duplicate published names (`Pconv`/`pconv` and seven others) are written together, and it posts to `prerotated_current_X` with every solver method, since `powerflow` solves FBS with NR (`arras-powerflow` decision 12.4), so the FBS autotest gives gridlabd's FBS results. `diesel_dg` has the engine formulas and a synchronous generator in `CONSTANTE` and `CONSTANTPQ` whose currents overwrite its parent's `current_X`, as in gridlabd; `CONSTANTP` and `DYN_SYNCHRONOUS` (deltamode) fail at init with messages that name them. The autotests `test_diesel_dg`, `test_windturbine_NR`, and `test_windturbine_FBS` are ported (13.8); the windturbine CSV weather's wind column is divided by 0.44704 in the ported copy, because `arras` climate converts CSV wind speeds from mph to m/s (`arras-climate` decision 9.9) while gridlabd copies the number. `test_fqm_constant_pq` is not ported: its feeder does not converge in `powerflow`'s NR (arras-energy/arras-powerflow#2), and its meter is a child of a node (arras-energy/arras-powerflow#1). |

## Conventions inherited

From `arras` ([DESIGN.md](https://github.com/arras-energy/arras/blob/main/DESIGN.md),
"Conventions inherited"), and through it the Eudoxys package guidelines
([eudoxys/claude](https://github.com/eudoxys/claude), `skills/eudoxys-package`):

- `src/` layout with the tests in `src/generators/_test/` and their data
  in `src/generators/_test/data/`, each with a README (`arras` decision
  1.11);
- one module per class with one public class; private helpers start
  with `_`;
- behavior from class event handlers `python:generators.EVENT` (`arras`
  decisions 1.13, 2.6); messages through `Runner.current()`;
- exceptions derived from `arras.exceptions.ArrasException`
  (`GeneratorsError`), arguments checked early;
- "Differences from gridlabd" numbered in each module docstring with the
  reference commit (`arras` decision 1.4);
- pinned runner and Python in CI; pylint informational; coverage
  informational;
- one concern per PR, each PR referencing an approved issue
  (`CONTRIBUTING.md`); every issue assigned (`assign-issues.yaml`).

Departures from the Eudoxys guidelines, as in `arras`: the `src/` layout,
the documentation at `arras-energy.github.io` rather than `eudoxys.com`,
and no `"eudoxys"` keyword (not a Eudoxys package; not installed with
`epm`).

## Module layout

```
src/generators/    gridlabd generators module (group 13), entry point generators:load
  __init__.py      package docs; load(model), classes(), event handlers (init, presync, sync, postsync), CLASSES
  diesel_dg.py     DieselDg: class diesel_dg (engine values, CONSTANTE and CONSTANTPQ synchronous generator)
  windturb_dg.py   WindturbDg: class windturb_dg (presets, Cp curves, induction and synchronous generators)
  inverter.py      Inverter: class inverter (legacy and four-quadrant, single-point and multipoint efficiency)
  battery.py       Battery: class battery (internal and legacy models)
  solar.py         Solar: class solar (power models, tilt models, climate, static, and player weather)
  _common.py       constants, runner access, messages, catchall messages, object state, C arithmetic, isa(); the value helpers of arras._values
  _test/           pytest tests; conftest.py (registry reset, GLPATH, model(), run(), errors(), warnings(), data fixture)
    data/          gridlabd generators autotests ported to arras, their players, port_autotests.py, the Yakima TMY3 file
      reference/   gridlabd's solar insolation references (copied from arras-climate)
  _validate/       results compared with gridlabd's solar references and autotest players (1.6)
# planned (open question 13)
  power_electronics.py, energy_storage.py, dc_dc_converter.py, rectifier.py,
  microturbine.py, central_dg_control.py, controller_dg.py
```

Dependencies on `arras` and the other module distributions:

```mermaid
graph LR
  generators --> arras.module
  generators --> arras.oclass
  generators --> arras.runner
  generators --> arras.exceptions
  generators --> arras.exitcodes
  generators --> arras._values
  generators -.-> powerflow
  generators -.-> climate
```

`powerflow` (`arras-powerflow`) is imported only for objects of `powerflow`
classes, and `climate` (`arras-climate`) only for models with climate
objects (1.2).

## Contracts

| function | called by | does |
|---|---|---|
| `load(model)` | `arras.model.Model.load_module("generators")` (entry point) | loads the module in `Module.registry`; registers the five classes (once per process); creates the `generators::` globals in the model |
| `init`, `presync`, `sync`, `postsync` `(name, t)` | the event handlers of the classes | the object behavior of each class (13.2); raise `GeneratorsError` outside a run |
| `classes()` | users | the registered classes of module `generators`, in registration order |

Outputs posted to a parent meter (13.3, 13.9):

| class | parent | posts |
|---|---|---|
| `inverter` (legacy) | `meter`, `triplex_meter` | adds `current_X` or `current_12` in the bottom-up pass, removes it in the post-top-down pass |
| `inverter` (four-quadrant) | `meter`, `triplex_meter` | adds `power_X` or `power_12` the same way |
| `battery` (legacy) | `meter`, `triplex_meter` | adds currents the same way |
| `windturb_dg` | `meter` | adds `prerotated_current_X` the same way, with every solver method |
| `diesel_dg` | `meter` | assigns `current_X` |
| `solar` | `inverter` | writes `V_In` and `I_In` |
| `battery` (internal) | `inverter` | writes `battery_soc` |

## Data sources and method

| output | source |
|---|---|
| solar insolation, DC power, voltage, current | the power and tilt models of gridlabd's `solar` (13.1, 13.4, 13.5), with the weather of a `climate` object, the static weather, or player values |
| inverter AC output | gridlabd's `inverter` (13.3, 13.5 to 13.7) |
| battery state of charge and output | gridlabd's `battery` (13.9) |
| wind turbine output | gridlabd's `windturb_dg` (13.9), with a `climate` object or static weather |
| diesel generator output and engine values | gridlabd's `diesel_dg` (13.9) |

The values are reproduced, not reconciled: the tests check gridlabd's
autotest assertions (13.8) and the validation reports the differences
from gridlabd's references (1.6).

## Files and formats

| format | read | write | reference |
|---|---|---|---|
| — | — | — | The package reads no files itself; weather files are read by `climate` (`arras-climate`) and players by `tape` (`arras-tape`). |

## Dependencies

| need | status |
|---|---|
| `arras` | ✔ `arras-energy/arras` `main` with the `generators` package removed (arras-energy/arras#102, which removes it): public modules, `arras._values` (1.1), and `Model.module_installer` (`arras` decision 6.17) for the tests |
| `arras-climate` | ✔ dependency (`requirements.txt`, 1.2): imported for models with climate objects; the ported autotests load `module climate;` (1.3) |
| `arras-powerflow` | ✔ dependency (`requirements.txt`, 1.2): imported for objects of `powerflow` classes; brings `arras-pypower`, numpy, and scipy; the ported autotests load `module powerflow;` (1.3) |
| `arras-assert`, `arras-tape` | test only: the ported autotests load `module assert;` and `module tape;` (1.3) |
| third-party packages | none directly |
| `gridlabd` install | not needed; gridlabd's players and references are committed (13.8) |

## Known issues to handle

- The package imports the private `arras._values` (1.1) and
  `powerflow._common.isa()` (1.2); `arras` and `arras-powerflow` check a
  change to them against this repository's tests by hand before merging
  it, and this repository's CI tests `arras` `main` and `arras-powerflow`
  `main` weekly.
- `powerflow` meters measure the current through the links of their top
  node, so a meter that is a child of a node measures the node's whole
  load; the ported four-quadrant autotests connect their meter with a
  link (13.8, arras-energy/arras-powerflow#1).
- The feeder of `test_fqm_constant_pq` does not converge in `powerflow`'s
  NR, so that autotest is not ported (13.9,
  arras-energy/arras-powerflow#2).
- The ported autotests are changed where `arras` needs it (IANA time
  zones, `starttime`, players for schedules, names, the linked meter, the
  windturbine CSV wind speeds; 13.8, 13.9, and
  `src/generators/_test/data/README.md`).
- The Yakima TMY3 file is a copy of the one in `arras-climate`,
  `arras-residential`, and `arras-commercial` (1.7); update the copies
  together.

## Open questions

13. (Numbered as in `arras`, where it was open question 13.) In which
    order should the remaining generators classes be ported? Proposed
    (`inverter`, `solar`, `battery`, `windturb_dg`, and `diesel_dg` are
    done): `energy_storage`, `power_electronics`, `dc_dc_converter`,
    `rectifier`, `microturbine`, `controller_dg`, `central_dg_control`,
    then the inverter modes of 13.6 and deltamode.
