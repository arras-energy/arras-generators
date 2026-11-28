"""The validation (`../_validate/validate_reference.py`, decision 1.6):
every case is within its tolerance, and the validation reads the
references and autotests of the test data"""
# pylint: disable=missing-function-docstring

import cmath
import importlib.util
import os

import pytest

PATH = os.path.join(os.path.dirname(__file__), "..", "_validate", "validate_reference.py")

def _validation():
    spec = importlib.util.spec_from_file_location("validate_reference", PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

validation = _validation()

def test_references():
    """Every reference, autotest, and player the validation reads is in the
    test data folder, and every autotest has an assert with a player"""
    for name in validation.SOLAR:
        assert os.path.isfile(os.path.join(validation.REFERENCE, f"{name}.csv")), name
    for name in validation.AUTOTESTS:
        path = os.path.join(validation.DATA, f"{name}.glm")
        with open(path, encoding="utf-8") as fh:
            found = validation.asserts(fh.read())
        assert found, name
        for item in found:
            assert os.path.isfile(os.path.join(validation.DATA, item["file"])), (name, item["file"])
            assert item["within"] > 0 and item["target"]

@pytest.mark.parametrize("case", validation.cases())
def test_validate(case):
    """Every value of the case is within its tolerance"""
    rows = validation.validate([case])
    assert rows and all(row["values"] > 0 for row in rows)
    assert [row for row in rows if row["outside"]] == []

def test_table():
    """The table has a row per case, and an unknown case is refused"""
    rows = [{"case": "x", "values": 1, "max_abs": 0.5, "at_abs": "row 2 a", "max_rel": 0.0,
        "at_rel": "", "rms_rel": 0.0, "outside": 1}]
    assert validation.table(rows).splitlines()[2] == "| x | 1 | 0.5 | row 2 a | 0 | - | 0 | 1 |"
    with pytest.raises(ValueError, match="unknown case"):
        validation.validate(["nonesuch"])

def test_metrics():
    """Errors, relative errors (only for references above the tolerance),
    and the count outside the tolerance"""
    row = validation.metrics("m", [("a", 1.1, 1.0), ("b", 0.0, 0.0), ("c", 0.5, 0.0)], lambda ref: 0.2)
    assert row["values"] == 3 and row["outside"] == 1
    assert row["max_abs"] == 0.5 and row["at_abs"] == "c"
    assert row["max_rel"] == pytest.approx(0.1) and row["at_rel"] == "a"
    inf, nan = float("inf"), float("nan")
    assert validation.metrics("m", [("a", inf, inf), ("b", nan, nan)], lambda ref: 0)["outside"] == 0
    assert validation.metrics("m", [("a", inf, 1.0), ("b", nan, 1.0)], lambda ref: 0)["outside"] == 2

def test_to_complex():
    """Rectangular, polar, and plain values"""
    assert validation.to_complex("+79.8747+0j") == complex(79.8747, 0)
    assert validation.to_complex("-3420  +1656.38i") == complex(-3420, 1656.38)
    assert validation.to_complex("12817.7") == complex(12817.7, 0)
    assert validation.to_complex("-1.5e-3-2j") == complex(-0.0015, -2)
    assert validation.to_complex("+2+90d") == pytest.approx(2j)
    assert validation.to_complex("+2+3.14159265358979r") == pytest.approx(cmath.rect(2, 3.14159265358979))

def test_interval():
    """The recorder interval falls on every player time"""
    assert validation.interval(["2010-06-01 00:00:00 PDT", "2010-06-01 07:00:00 PDT", "2010-06-01 08:00:00 PDT"]) == 3600
    assert validation.interval(["2009-06-01 06:15:00 PDT", "2009-06-01 07:00:00 PDT"]) == 2700
    assert validation.interval(["2010-01-01 00:00:00"]) == 3600

def test_asserts():
    """Asserts with players, their fields, and commented-out lines ignored"""
    glm = """object meter {
    object complex_assert { target "V_Out"; operation REAL; within 0.1;
        object player { property value; //file "old.player";
            file new.player; };
    };
    object double_assert { target x; value 1; within 2; };
}"""
    found = validation.asserts(glm)
    assert len(found) == 1
    assert {k: found[0][k] for k in ("kind", "target", "within", "operation", "file")} == \
        {"kind": "complex", "target": "V_Out", "within": 0.1, "operation": "REAL", "file": "new.player"}
    assert glm[found[0]["start"]:found[0]["open"]].startswith("object complex_assert")

def test_read_csv(tmp_path):
    """Data rows without `#` lines or blank lines"""
    path = tmp_path / "a.csv"
    path.write_text("# timestamp,x\n2020-01-01 00:00:00 PST\t,\t1\n\n   \n", encoding="utf-8")
    assert validation._read_csv(str(path)) == [["2020-01-01 00:00:00 PST", "1"]] # pylint: disable=protected-access

def test_failed_run(tmp_path):
    """A failed run raises, and so does an autotest without a player assert"""
    with pytest.raises(RuntimeError, match="failed with exit code"):
        validation._failed("x", type("R", (), {"returncode": 1, "stderr": ["e"]})()) # pylint: disable=protected-access
    with pytest.raises(RuntimeError, match="no assert compares with a player"):
        validation.AUTOTESTS.append("test_solar_parent_err")
        try:
            validation.autotest("test_solar_parent_err", str(tmp_path))
        finally:
            validation.AUTOTESTS.remove("test_solar_parent_err")
