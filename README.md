[![Validation](https://github.com/arras-energy/arras-generators/actions/workflows/validate.yaml/badge.svg)](https://github.com/arras-energy/arras-generators/actions/workflows/validate.yaml)
[![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Farras-energy.github.io%2Farras-generators%2Fcoverage%2Fbadge.json)](https://arras-energy.github.io/arras-generators/coverage/)
[![Documentation](https://github.com/arras-energy/arras-generators/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/arras-energy/arras-generators/actions/workflows/deploy-pages.yml)

# arras-generators

The gridlabd `generators` module for [Arras Energy](https://www.arras.energy/), implemented in Python for the [`arras`](https://github.com/arras-energy/arras) engine. Its objects model distributed generation on `powerflow` networks during an `arras` simulation: a `solar` array converts the insolation of a `climate` object, or of player values, to DC power; an `inverter` converts DC power to AC with its efficiency (legacy `CONSTANT_PF` types, and four-quadrant `CONSTANT_PF` and `CONSTANT_PQ` modes with single-point or multipoint efficiency) and posts it to its parent `meter` or `triplex_meter`; a `battery` follows the DC power of its inverter (the internal model) or a meter's load (the legacy model); a `windturb_dg` is a wind turbine with an induction or synchronous generator driven by a `climate` object or static weather; and a `diesel_dg` is a diesel engine and synchronous generator in its constant-voltage and constant-PQ modes. The package provides five of the twelve classes gridlabd's `module/generators` registers, and the `generators::` globals; the other classes, the other inverter modes, and deltamode are to follow. gridlabd's quirks are kept or fixed as each class's documentation lists. The package reproduces the `Insolation` that gridlabd's `solar` objects recorded with the Yakima weather and the values that gridlabd's generators autotests assert (see `src/generators/_validate/README.md`).

## Documentation

See https://arras-energy.github.io/arras-generators for the classes, their properties and behavior, and the differences from gridlabd.

See https://arras-energy.github.io/arras for the `arras` engine, and https://docs.gridlabd.us/ for HiPAS GridLAB-D.

## Installation

`arras` installs this package itself the first time a model loads the module (`module generators;`) and no installed package provides it: it finds this repository, `arras-energy/arras-generators`, and installs it with `pip` into the running Python (see `arras.model.install_module()`). To install it ahead of time, for example on a computer without network access at run time:

```bash
pip install "arras-generators @ git+https://github.com/arras-energy/arras-generators"
```

The package needs Python 3.12 and `arras`, which `pip` installs from `arras-energy/arras` when it is not installed already; an installed `arras` is kept. The inverters, batteries, wind turbines, and diesel generators connect to the meters of the `powerflow` module, which is installed with `arras`. Solar arrays and wind turbines can get their weather from the `climate` module (distribution `arras-climate`), which `arras` installs in the same way when a model loads it; without a `climate` object a solar array uses its static weather or its player values.

## Example

A model loads the module as gridlabd does, with `module generators;`. A solar array in player mode on a PWM inverter, connected to a powerflow meter: the inverter posts its output to its parent meter in each pass, so the powerflow solution includes it:

```python
>>> from arras import Model, Runner
>>> import generators
>>> m = Model()
>>> m.read_glm("""
... clock { starttime "2020-06-01 12:00:00 UTC"; stoptime "2020-06-01 12:00:00 UTC"; }
... module powerflow;
... module generators;
... object node { name n1; phases ABCN; nominal_voltage 2401.8; bustype SWING; }
... object link { name l1; from n1; to m1; phases ABCN; }
... object meter { name m1; phases ABCN; nominal_voltage 2401.8; }
... object inverter { name inv; parent m1; inverter_type PWM; generator_mode CONSTANT_PF; generator_status ONLINE; rated_power 10 kVA; }
... object solar {
...     name pv; parent inv; SOLAR_TILT_MODEL PLAYERVALUE; Insolation 92.902 W/sf; area 1000 sf;
...     panel_type SINGLE_CRYSTAL_SILICON; generator_mode SUPPLY_DRIVEN; generator_status ONLINE;
... }
... """)
>>> Runner(model=m).returncode
0
>>> round(float(m.get_property("inv", "VA_Out").split("+")[0]))     # VA
14969
```

The array gets its insolation from a `climate` object, or from the model in player mode as here; the inverter converts the DC power with its efficiency (0.9 for `PWM` by default).

The classes are registered in gridlabd's relative order:

```python
>>> [oclass.name for oclass in generators.classes()]
['diesel_dg', 'windturb_dg', 'inverter', 'battery', 'solar']
```

## Maintenance

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install -e . pytest pytest-cov
pip install --no-deps "arras-assert @ git+https://github.com/arras-energy/arras-assert" \
    "arras-climate @ git+https://github.com/arras-energy/arras-climate" \
    "arras-tape @ git+https://github.com/arras-energy/arras-tape"
pip install "arras-powerflow @ git+https://github.com/arras-energy/arras-powerflow"
pytest --cov                                               # tests, with coverage
python3 src/generators/_validate/validate_reference.py    # values against gridlabd's references
python3 .github/check_manifest.py                          # MANIFEST.md covers every file
python3 .github/datamodel.py                               # DATAMODEL.json and DATAMODEL.md from the classes
make docs                                                  # documentation in docs/
```

The ported gridlabd autotests load the `assert`, `climate`, `powerflow`, and `tape` modules, so the tests need `arras-assert`, `arras-climate`, `arras-powerflow`, and `arras-tape`; `--no-deps` keeps the installed `arras`, and `arras-powerflow` is installed with its dependencies (`numpy`, `scipy`, `arras-pypower`), which `arras` no longer provides (arras-energy/arras#131). To test with an `arras` working copy rather than its `main`, install it first (`pip install -e ../arras`), then this package with `pip install --no-deps -e .`, so that `pip` keeps it. See `src/generators/_test/README.md` for what the tests check and `src/generators/_validate/README.md` for the validation. The coverage report for `main` is published at https://arras-energy.github.io/arras-generators/coverage/.

Contributors: see [CONTRIBUTING.md](CONTRIBUTING.md). The design and its decisions are in [DESIGN.md](DESIGN.md), a map of the files in [MANIFEST.md](MANIFEST.md), and the data dictionary of the classes in [DATAMODEL.json](DATAMODEL.json), with its Mermaid diagrams in [DATAMODEL.md](DATAMODEL.md).

## Source Code Repositories

See https://github.com/arras-energy for the project's repositories.
