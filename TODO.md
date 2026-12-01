# Package

- [x] Move the `generators` package from `arras` to its own distribution (see `DESIGN.md` group 1, arras-energy/arras#101)
- [x] Validation against gridlabd's solar insolation references and the autotests' players (see `src/generators/_validate/`)
- [x] Doctests of the README and the module docstrings
- [x] Create the `approved` and `priority: *` labels
- [x] Check the open `arras` issues for ones specific to the package (none: arras-energy/arras#65 and #72 are `powerflow` defects; they moved with it to arras-energy/arras-powerflow#1 and #2)
- [ ] GitHub Pages deploys from the Documentation workflow (https://arras-energy.github.io/arras-generators; set Pages source to GitHub Actions)
- [x] Re-run Validation after arras-energy/arras#102 is merged (merged 2026-11-28; Validation passes on `main` since 2026-11-30, with `arras-powerflow` installed, #2)
- [x] Data dictionary `DATAMODEL.json` and its Mermaid diagrams `DATAMODEL.md`, maintained by `.github/datamodel.py` (decision 1.8, #4)
- [ ] First release (`YEAR.MONTH.0`), after arras-energy/arras#102 is on `arras` `main`

# Module

- [x] `inverter` and `solar` (decision 13.1)
- [x] `battery`, `windturb_dg`, and `diesel_dg` (decision 13.9)
- [x] The gridlabd autotests that use these classes and the Yakima weather, ported (decision 13.8)
- [ ] The remaining classes: `energy_storage`, `power_electronics`, `dc_dc_converter`, `rectifier`, `microturbine`, `controller_dg`, `central_dg_control` (`DESIGN.md` open question 13)
- [ ] The inverter modes of decision 13.6 and deltamode
- [ ] Port `test_fqm_constant_pq` and put the four-quadrant meter back under node 645 once arras-energy/arras-powerflow#2 and #1 are fixed
- [ ] Port the autotests that need the CA-Chino weather file
- [x] Documentation of every class: `__all__` in `src/generators/__init__.py` lists the five classes and their modules, so pdoc publishes a page for each (decision 1.5)
- [ ] Raise test coverage of `battery.py` (46.5%; the legacy split-phase, temperature, and `CONSTANT_V` paths)
