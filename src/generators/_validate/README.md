Validation
----------

## Values against gridlabd's references

Does the package give the values that gridlabd gives for the same models?
The tests check that the ported gridlabd autotests pass their assertions
(decision 13.8); this measures how close the values are and records the
figures (decision 1.6). The class definitions are checked against
gridlabd's published properties by `../_test/test_generators_module.py`.

Run it from the repository root, with the package, `arras-assert`,
`arras-climate`, `arras-powerflow`, and `arras-tape` installed:

	python3 src/generators/_validate/validate_reference.py [CASE ...]

`CASE` is the name of a solar reference (`solar_position`,
`solar_solpos`, `solar_ideal`) or of an autotest
(`test_multipoint_inverter`, ...; the list is `AUTOTESTS` in the script).
It prints a markdown table of the metrics of each case and exits with the
number of cases that have values outside the tolerance.
`../_test/test_validate_reference.py` runs every case and checks that
none has, so a change that moves a value outside its tolerance shows up as
a test failure. The whole validation takes about 40 seconds (12 of them
the year of `test_solar_climate_default_playerval`).

### Inputs

| Input | File | Basis |
| ----- | ---- | ----- |
| solar insolation | `../_test/data/reference/solar_position.csv`, `solar_solpos.csv`, `solar_ideal.csv` | written by gridlabd (master 076e78a; `make_reference.py` in `arras-climate`): the `Insolation` (W/sf) of a `solar` object every 15 minutes for two days of May 2006 with the Yakima weather, with the Liu-Jordan and SOLPOS tilt models on a fixed array facing 200 degrees, and with the ideal orientation (192 values each) |
| autotest players | `../_test/data/*.player` named by the asserts (`solar_Vout.player`, `MPINV_OUT1.player`, `constant*meterPower_*_efficiency.player`, `solar_playerval_VA_Out.player`, `diesel_brake_hp.player`, `windpower_assert.player`) | gridlabd's values that the autotests of `module/generators/autotest/` (master 076e78a) assert the objects' properties against, each `within` its assert's tolerance (the assert's `operation`: `FULL` compares real and imaginary parts, `REAL` the real part) |
| models | `../_test/data/test_*.glm` (the nine of `AUTOTESTS`) | the ported gridlabd autotests (changes in `../_test/data/README.md`) |
| weather | `../_test/data/WA-Yakima_Air_Terminal.tmy3`, `Standard_Weather.csv`, `Yakima_*.player` | the weather the references and autotests read |

### Procedure

1. For each case, copy the test data to a new temporary folder and run the
   model there with `arras.runner.Runner`, with module installs turned
   off (`run()`).
2. Solar references (`solar()`): run the model of `make_reference.py`
   with the one solar object of the case (the first triplex meter is a
   swing bus, since `arras` needs one), record `Insolation` every 15
   minutes with 12 significant digits (`double_format`), and compare each
   value with gridlabd's; a value is outside the tolerance when its error
   is larger than 1e-5 of the reference, or 1e-6 W/sf for a smaller
   reference (the tolerance of `../_test/test_generators_reference.py`).
   A reference time without a record counts as outside.
3. Autotests (`autotest()`): find each `complex_assert` and
   `double_assert` that compares with a player (`asserts()`); next to it,
   add a recorder of its target property at an interval that falls on
   every time of the player (the greatest common divisor of their
   differences, `interval()`), with 12 significant digits
   (`double_format`, `complex_format`), and turn the assert off
   (`status ASSERT_NONE`), since the recorder's time steps fall between
   the player's times, where the player still holds its previous value.
   At each player time, compare the recorded value with the player's as
   the assert does (`FULL`: real and imaginary parts, each a value;
   `REAL` and `double_assert`: the number); a value is outside the
   tolerance when its error is larger than the assert's `within`. Values
   in polar notation (`d`, `r`) are converted to rectangular. A player
   time without a record counts as outside.
4. Metrics (`metrics()`): the number of values, the largest absolute and
   relative errors and where they occur, the root mean square relative
   error (over the references larger than their tolerance), and the
   number of values outside the tolerance.

A recorder with an interval samples the value that the assert compares;
one that records on change (`interval -1`) takes some values before the
time step's last pass (for example, a wind turbine's power at the hour,
when the weather changes), so it is not used.

### Results

2026-11-28, `arras-generators` 0.0.0 (the code moved from `arras`
904da6d), `arras` with the `generators` package removed
(arras-energy/arras#102),
Python 3.12.3:

| Case | Values | Max abs error | at | Max rel error | at | RMS rel error | Outside tolerance |
| ---- | -----: | ------------: | -- | ------------: | -- | ------------: | ----------------: |
| solar_position Insolation (W/sf) | 192 | 4.99e-05 | 2006-05-01 13:15:00 PDT | 4.55e-06 | 2006-05-01 19:45:00 PDT | 9.99e-07 | 0 |
| solar_solpos Insolation (W/sf) | 192 | 4.97e-05 | 2006-05-02 15:30:00 PDT | 2.81e-06 | 2006-05-01 18:15:00 PDT | 8.63e-07 | 0 |
| solar_ideal Insolation (W/sf) | 192 | 4.96e-05 | 2006-05-01 10:00:00 PDT | 2.57e-06 | 2006-05-01 20:00:00 PDT | 8.85e-07 | 0 |
| test_Vout_PV V_Out (solar_Vout.player) | 12 | 4.95e-05 | 2010-01-01 11:00:00 re | 6.24e-07 | 2010-01-01 11:00:00 re | 3.93e-07 | 0 |
| test_Vout_PV_solar_no_Parent V_Out (solar_Vout.player) | 12 | 4.95e-05 | 2010-01-01 11:00:00 re | 6.24e-07 | 2010-01-01 11:00:00 re | 3.93e-07 | 0 |
| test_multipoint_inverter VA_Out (MPINV_OUT1.player) | 160 | 0.026 | 2009-06-02 11:00:00 re | 4.02e-05 | 2009-06-01 06:15:00 re | 1.37e-05 | 0 |
| test_4quad_inv_modes_PF_PQ_default_efficiency measured_power (constantPQmeterPower_static_efficiency.player) | 44 | 7.37e-05 | 2010-06-01 18:00:00 im | 3.89e-08 | 2010-06-01 12:00:00 re | 1.26e-08 | 0 |
| test_4quad_inv_modes_PF_PQ_default_efficiency measured_power (constantPFmeterPower_static_efficiency.player) | 44 | 0.0689 | 2010-06-01 02:00:00 im | 2.8e-05 | 2010-06-01 01:00:00 im | 8.52e-06 | 0 |
| test_4quad_inv_modes_PF_PQ_multipoint_efficiency measured_power (constantPQmeterPower_multi_efficiency.player) | 44 | 0.05 | 2010-06-01 09:00:00 im | 1.47e-05 | 2010-06-01 03:00:00 im | 6.53e-06 | 0 |
| test_4quad_inv_modes_PF_PQ_multipoint_efficiency measured_power (constantPFmeterPower_multi_efficiency.player) | 34 | 0.0237 | 2010-06-01 13:00:00 re | 4.69e-05 | 2010-06-01 21:00:00 re | 1.11e-05 | 0 |
| test_solar_climate_default_playerval VA_Out (solar_playerval_VA_Out.player) | 5110 | 0.044 | 2009-09-10 11:00:00 | 1.71e-05 | 2009-02-14 17:00:00 | 1.23e-05 | 0 |
| test_diesel_dg brake_hp (diesel_brake_hp.player) | 1 | 0.028 | 2010-01-01 00:00:00 | 2.18e-06 | 2010-01-01 00:00:00 | 2.18e-06 | 0 |
| test_windturbine_NR power_out_real (windpower_assert.player) | 136 | 0.0585 | 2009-01-04 09:45:00 | 1.2e-08 | 2009-01-04 09:45:00 | 4.05e-09 | 0 |
| test_windturbine_FBS power_out_real (windpower_assert.player) | 136 | 0.0585 | 2009-01-04 09:45:00 | 1.2e-08 | 2009-01-04 09:45:00 | 4.05e-09 | 0 |

Every value is within its tolerance. The solar insolation is within
5e-5 W/sf (relative 4.6e-6) of gridlabd's in every 15 minutes, which the
rounding of the reference files' values accounts for; the autotest values
are within relative errors of 5e-5, most of them within the rounding of
the players' 6 significant digits. The wind turbine values are within
0.06 W of gridlabd's, far inside the NR autotest's 5000 W and the FBS
autotest's 5 W (`arras` solves FBS with NR, `arras` decision 12.4).

### Known gaps

- The validation covers the classes and modes that the autotests and the
  references exercise: `solar` (default and flat plate power models,
  three tilt models, player and climate weather), legacy PWM and
  four-quadrant `CONSTANT_PF` and `CONSTANT_PQ` inverters with
  single-point and multipoint efficiency, `diesel_dg` in `CONSTANTPQ`,
  and `windturb_dg` with a climate object. No gridlabd reference covers
  `battery` (the tests check it against the formulas of `battery.cpp`).
- The four-quadrant autotests' meter is connected by a link instead of
  being a child of node 645 (arras-energy/arras-powerflow#1), and
  `test_fqm_constant_pq` is not ported (arras-energy/arras-powerflow#2); see
  `../_test/data/README.md`.
- The autotests that need the CA-Chino weather file, and those of classes
  and modes not ported yet, are not ported, so they are not validated.
- Timestamps are compared by their local date and time; the repeated hour
  at the end of daylight saving time is not distinguished (no reference
  covers it).
- There is no pass/fail threshold other than the tolerances of the
  references and the asserts.

### Comparison with published methods

gridlabd's `solar` and `windturb_dg` models are documented in the
[Generators module](https://docs.gridlabd.us/index.html?owner=arras-energy&project=gridlabd&doc=/Module/Generators.md)
documentation; gridlabd's photovoltaic output was validated against NREL's
System Advisor Model (Tuffner et al., "Incorporation of NREL Solar Advisor
Model Photovoltaic Capabilities with GridLAB-D", 2012, cited in
`test_solar_climate_default_playerval.glm`). This package reproduces
gridlabd's values, so those comparisons carry over within the errors
above.
