# pylint: disable=line-too-long
"""Values of the `generators` module against independent reference values

Two kinds of reference (decision 1.6), both written by gridlabd (master
076e78a):

1. Solar insolation: the `Insolation` that gridlabd `solar` objects
   recorded every 15 minutes for two days with the Yakima weather, with
   the Liu-Jordan (`solar_position`) and SOLPOS (`solar_solpos`) tilt
   models on a fixed array and with the ideal orientation (`solar_ideal`)
   (`../_test/data/reference/`), within the relative 1e-5 (absolute 1e-6)
   of `../_test/test_generators_reference.py`.
2. Autotest players: the values that the ported gridlabd autotests
   (`../_test/data/test_*.glm`) assert their objects' properties against,
   read from the players of their `complex_assert` and `double_assert`
   objects, within each assert's own `within` (decision 13.8).

Run it from the repository root, with the package, `arras-assert`,
`arras-climate`, `arras-powerflow`, and `arras-tape` installed:

    python3 src/generators/_validate/validate_reference.py [CASE ...]

`CASE` is a reference name (`solar_position`, ...) or an autotest name
(`test_multipoint_inverter`, ...). It prints a markdown table of the
metrics of each case and exits with the number of cases that have values
outside the tolerance. `../_test/test_validate_reference.py` runs every
case and checks that none has.
"""

import os
import re
import sys
import csv
import math
import cmath
import shutil
import tempfile
import datetime

from arras.oclass import Class
from arras.module import Module
from arras.model import Model
from arras.runner import Runner

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_test", "data")
"""The test data folder (ported autotests, gridlabd players and outputs)"""

REFERENCE = os.path.join(DATA, "reference")
"""gridlabd's solar insolation references"""

SOLAR = {
    "solar_position": "orientation FIXED_AXIS; SOLAR_TILT_MODEL DEFAULT; orientation_azimuth 200;",
    "solar_solpos": "orientation FIXED_AXIS; SOLAR_TILT_MODEL SOLPOS; orientation_azimuth 200;",
    "solar_ideal": "orientation DEFAULT;",
}
"""The solar objects of `arras-climate`'s `make_reference.py`, by
reference file name (as in `../_test/test_generators_reference.py`)"""

SOLAR_REL, SOLAR_ABS = 1e-5, 1e-6
"""Tolerance of an insolation value (W/sf): relative, with an absolute floor"""

SOLAR_MODEL = """clock {{ timezone "America/Los_Angeles"; starttime '2006-05-01 00:00:00'; stoptime '2006-05-03 00:00:00'; }}
#set double_format=%+.12lg
module tape;
module powerflow {{ solver_method NR; default_maximum_voltage_error 1e-9; line_limits FALSE; }};
module generators;
module climate;
object climate {{ name Yakima; tmyfile "WA-Yakima_Air_Terminal.tmy3"; }}
object triplex_meter {{ name tm; phases AS; voltage_1 120; voltage_2 120; voltage_N 0; nominal_voltage 120; bustype SWING; }}
object triplex_meter {{ name tpm; phases AS; parent tm; nominal_voltage 120; }}
object inverter {{ name inv; phases CS; parent tpm; rated_power 2500000; }}
object solar {{ name {name}; parent inv; area 141.76 ft^2; tilt_angle 30.0; efficiency 0.05;
    SOLAR_POWER_MODEL FLATPLATE; {options} latitude 46.6; longitude -120.5;
    object recorder {{ file "{name}.csv"; interval 900; property Insolation; }}; }}
"""
"""The reference model of one solar object; the first triplex meter is a
swing bus, since `arras` needs one (gridlabd's FBS run had none)"""

AUTOTESTS = [
    "test_Vout_PV",
    "test_Vout_PV_solar_no_Parent",
    "test_multipoint_inverter",
    "test_4quad_inv_modes_PF_PQ_default_efficiency",
    "test_4quad_inv_modes_PF_PQ_multipoint_efficiency",
    "test_solar_climate_default_playerval",
    "test_diesel_dg",
    "test_windturbine_NR",
    "test_windturbine_FBS",
]
"""The ported autotests whose asserts compare with gridlabd players"""

FORMATS = "#set double_format=%+.12lg\n#set complex_format=%+.12lg%+.12lg%c\n"
"""Recorded values with 12 significant digits (the defaults write 6)"""

def cases() -> list[str]:
    """The names of every case"""
    return list(SOLAR) + AUTOTESTS

def copy_data(folder:str) -> None:
    """Copy the test data files (not the reference folder) to `folder`"""
    for name in os.listdir(DATA):
        if os.path.isfile(os.path.join(DATA, name)):
            shutil.copy(os.path.join(DATA, name), os.path.join(folder, name))

def run(folder:str, glm:str) -> Runner:
    """Run the GLM text `glm` in `folder` with module installs turned off"""
    cwd = os.getcwd()
    os.chdir(folder)
    Class.reset()
    Module.reset()
    installer, Model.module_installer = Model.module_installer, None
    try:
        model = Model()
        model.read_glm(glm)
        return Runner(model=model)
    finally:
        Model.module_installer = installer
        Class.reset()
        Module.reset()
        os.chdir(cwd)

def _failed(case:str, runner:Runner) -> None:
    """Raise when a run did not succeed"""
    if runner.returncode != 0:
        raise RuntimeError(f"{case} failed with exit code {runner.returncode}: {runner.stderr[-3:]}")

def metrics(case:str, pairs:list[tuple[str,float,float]], tolerance) -> dict:
    """Error metrics of `(where, value, reference)` pairs; `tolerance(ref)`
    is the largest error accepted; relative errors are taken over the
    references larger than their tolerance (a smaller one, such as the
    imaginary part of a polar value at 180 degrees, has no meaningful
    relative error)"""
    row = {"case": case, "values": len(pairs), "max_abs": 0.0, "at_abs": "",
        "max_rel": 0.0, "at_rel": "", "rms_rel": 0.0, "outside": 0}
    squares = []
    for where, value, ref in pairs:
        same = value == ref or (math.isnan(value) and math.isnan(ref)) # equal infinities, nan for nan
        err = 0.0 if same else abs(value - ref)
        if err > row["max_abs"]:
            row["max_abs"], row["at_abs"] = err, where
        if abs(ref) > tolerance(ref):
            rel = err / abs(ref)
            squares.append(rel*rel)
            if rel > row["max_rel"]:
                row["max_rel"], row["at_rel"] = rel, where
        if not err <= tolerance(ref):
            row["outside"] += 1
    row["rms_rel"] = math.sqrt(sum(squares)/len(squares)) if squares else 0.0
    return row

def to_complex(text:str) -> complex:
    """A recorded or player value as a complex number: rectangular
    (`+79.8747+0j`, `-3420  +1656.38i`), polar with the angle in degrees
    (`+283.858-107.458d`) or radians (`r`), or a number (`12817.7`)"""
    text = re.sub(r"\s+", "", text)
    notation = text[-1] if text and text[-1] in "ijdr" else ""
    text = text.rstrip("ijdr")
    for k in range(len(text)-1, 0, -1):
        if text[k] in "+-" and text[k-1] not in "eE":
            a, b = float(text[:k]), float(text[k:])
            if notation == "d":
                return cmath.rect(a, math.radians(b))
            if notation == "r":
                return cmath.rect(a, b)
            return complex(a, b)
    return complex(float(text), 0.0)

def _read_csv(path:str) -> list[list[str]]:
    """The data rows of a recorder file or a player (no `#` lines, no
    blank lines)"""
    with open(path, encoding="utf-8") as fh:
        return [[x.strip() for x in row] for row in csv.reader(fh)
            if len(row) > 1 and not row[0].lstrip().startswith("#")]

def solar(case:str, folder:str) -> list[dict]:
    """Row of the insolation errors of one gridlabd solar reference (192
    values); a reference time without a record counts as outside"""
    shutil.copy(os.path.join(DATA, "WA-Yakima_Air_Terminal.tmy3"), folder)
    runner = run(folder, SOLAR_MODEL.format(name=case, options=SOLAR[case]))
    _failed(case, runner)
    actual = {row[0]: float(row[1]) for row in _read_csv(os.path.join(folder, f"{case}.csv"))}
    expected = {row[0]: float(row[1]) for row in _read_csv(os.path.join(REFERENCE, f"{case}.csv"))}
    pairs = [(t, actual[t], ref) for t, ref in expected.items() if t in actual]
    row = metrics(f"{case} Insolation (W/sf)", pairs, lambda ref: max(SOLAR_REL*abs(ref), SOLAR_ABS))
    row["outside"] += len(expected) - len(pairs)
    return [row]

def asserts(glm:str) -> list[dict]:
    """The `complex_assert` and `double_assert` objects of GLM text that
    compare with a player: `start` (offset of the object), `open` (offset
    after its opening brace), `kind`,
    `target`, `within`, `operation` (`FULL` unless set), `file`"""
    result = []
    for match in re.finditer(r"object\s+(complex|double)_assert\s*\{", glm):
        depth, end = 0, match.end() - 1
        for end in range(match.end() - 1, len(glm)):
            depth += {"{": 1, "}": -1}.get(glm[end], 0)
            if depth == 0:
                break
        body = "\n".join(line.split("//", 1)[0] for line in glm[match.end():end].splitlines())
        player = re.search(r"\bfile\s+\"?([^\";\s]+)\"?\s*;", body)
        if player is None:
            continue
        field = lambda name, body=body: (re.search(rf"\b{name}\s+\"?([^\";\s]+)\"?\s*;", body) or [None, None])[1]
        result.append({"start": match.start(), "open": match.end(), "kind": match.group(1), "target": field("target"),
            "within": float(field("within")), "operation": field("operation") or "FULL", "file": player.group(1)})
    return result

def _local(text:str) -> str:
    """The local date and time of a timestamp, without its zone"""
    return text.strip()[:19]

def interval(times:list[str]) -> int:
    """Recorder interval (s) that samples every one of the local times: the
    greatest common divisor of their differences, or an hour for one time"""
    seconds = [datetime.datetime.strptime(_local(t), "%Y-%m-%d %H:%M:%S").timestamp() for t in times]
    step = 0
    for a, b in zip(seconds, seconds[1:]):
        step = math.gcd(step, int(round(b - a)))
    return step or 3600

def autotest(case:str, folder:str) -> list[dict]:
    """A row per assert of an autotest: the asserted property is recorded
    next to the assert at an interval that falls on every player time (a
    recorder with an interval samples the value that the assert compares;
    one that records on change takes some values before the time step's
    last pass), the assert is turned off (`status ASSERT_NONE`, since the
    recorder's time steps fall between the player's times), and at each player time the recorded value is compared with
    the player's value as the assert compares them (`FULL`: real and
    imaginary parts, `REAL`: real part; `double_assert`: the number); a
    player time without a record counts as outside"""
    copy_data(folder)
    with open(os.path.join(folder, f"{case}.glm"), encoding="utf-8") as fh:
        glm = fh.read()
    found = asserts(glm)
    if not found:
        raise RuntimeError(f"{case}: no assert compares with a player")
    for item in found:
        item["player"] = _read_csv(os.path.join(folder, item["file"]))
    for k, item in reversed(list(enumerate(found))):
        step = interval([row[0] for row in item["player"]])
        recorder = f'object recorder {{ file "validate_{k}.csv"; property {item["target"]}; interval {step}; }};\n'
        glm = glm[:item["start"]] + recorder + glm[item["start"]:item["open"]] + " status ASSERT_NONE;" + glm[item["open"]:]
    runner = run(folder, FORMATS + glm)
    _failed(case, runner)
    rows = []
    for k, item in enumerate(found):
        records = {_local(row[0]): to_complex(row[1]) for row in _read_csv(os.path.join(folder, f"validate_{k}.csv"))}
        pairs, missing = [], 0
        for row in item["player"]:
            when, ref = _local(row[0]), to_complex(row[1])
            if when not in records:
                missing += 1
                continue
            value = records[when]
            parts = [("", value.real, ref.real)]
            if item["kind"] == "complex" and item["operation"] == "FULL":
                parts = [(" re", value.real, ref.real), (" im", value.imag, ref.imag)]
            pairs.extend((when + part, got, want) for part, got, want in parts)
        row = metrics(f"{case} {item['target']} ({item['file']})", pairs, lambda ref, within=item["within"]: within)
        row["outside"] += missing
        rows.append(row)
    return rows

def validate(names:list[str]|None=None) -> list[dict]:
    """Metrics of the cases (all of them by default), each run in a new
    temporary folder"""
    rows = []
    for name in names or cases():
        with tempfile.TemporaryDirectory() as folder:
            if name in SOLAR:
                rows.extend(solar(name, folder))
            elif name in AUTOTESTS:
                rows.extend(autotest(name, folder))
            else:
                raise ValueError(f"unknown case '{name}' (cases: {', '.join(cases())})")
    return rows

def table(rows:list[dict]) -> str:
    """Markdown table of the metrics"""
    lines = ["| Case | Values | Max abs error | at | Max rel error | at | RMS rel error | Outside tolerance |",
        "| ---- | -----: | ------------: | -- | ------------: | -- | ------------: | ----------------: |"]
    for row in rows:
        lines.append(f"| {row['case']} | {row['values']} | {row['max_abs']:.3g} | {row['at_abs'] or '-'} "
            f"| {row['max_rel']:.3g} | {row['at_rel'] or '-'} | {row['rms_rel']:.3g} | {row['outside']} |")
    return "\n".join(lines)

def main(args:list[str]) -> int:
    """Print the table of the cases named (all by default); returns the
    number of cases with values outside the tolerance"""
    rows = validate(args)
    print(table(rows))
    return sum(1 for row in rows if row["outside"])

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
