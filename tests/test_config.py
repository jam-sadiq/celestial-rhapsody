"""Tests for reading input files.

The read_config tests are the original project tests, kept unchanged apart from
the import and the location of the data files.
"""

import json
from pathlib import Path

import numpy as np
import pytest

from celestial_rhapsody.config import load_system, read_config, system_from_dict

DATA = Path(__file__).parent / "data"
EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


# --- original tests -------------------------------------------------------
def test_util_input_empty_config():
    var_a, var_b = read_config(DATA / "config_1.txt")
    assert not bool(var_a)
    assert not bool(var_b)


def test_util_input_global_only():
    var_a, var_b = read_config(DATA / "config_2.txt")
    assert var_a == [1.0]
    assert not bool(var_b)


def test_util_input_planet_only():
    var_a, var_b = read_config(DATA / "config_3.txt")
    assert not bool(var_a)
    assert var_b == [["Earth", 0.5, 1.0, 2.0, 0.01, 0.02]]


def test_util_input_global_1_planet():
    var_a, var_b = read_config(DATA / "config_4.txt")
    assert var_a == [1.0]
    assert var_b == [["Earth", 0.5, 1.0, 2.0, 0.01, 0.02]]


def test_util_input_global_2_planets():
    var_a, var_b = read_config(DATA / "config_5.txt")
    assert var_a == [1.0]
    assert var_b == [
        ["Earth", 0.5, 1.0, 2.0, 0.01, 0.02],
        ["Mars", 0.4, -5.0, 2.0, 0.04, 0.01],
    ]


def test_util_input_global_type():
    var_a, var_b = read_config(DATA / "config_6.txt")
    assert isinstance(var_a[0], float)
    assert isinstance(var_a[1], float)
    assert isinstance(var_a[2], int)
    assert var_b == []


def test_read_config_missing_file():
    with pytest.raises(RuntimeError):
        read_config(DATA / "does_not_exist.txt")


# --- new: loading systems -------------------------------------------------
def test_txt_and_json_examples_agree():
    a = load_system(EXAMPLES / "three_body.txt")
    b = load_system(EXAMPLES / "three_body.json")
    assert a.names == b.names
    np.testing.assert_allclose(a.positions, b.positions)
    np.testing.assert_allclose(a.velocities, b.velocities)
    assert (a.G, a.dt, a.final_time) == (b.G, b.dt, b.final_time)


@pytest.mark.parametrize("name", ["three_body.json", "figure_eight.json", "inner_solar_system.json"])
def test_examples_load(name):
    assert load_system(EXAMPLES / name).n_bodies >= 3


def test_json_missing_field():
    with pytest.raises(ValueError, match="missing"):
        system_from_dict({"bodies": [{"mass": 1, "position": [0, 0]}]})


def test_json_negative_mass():
    with pytest.raises(ValueError, match="mass"):
        system_from_dict({"bodies": [{"mass": -1, "position": [0, 0], "velocity": [0, 0]}]})


def test_json_mixed_dimensions():
    with pytest.raises(ValueError):
        system_from_dict({"bodies": [
            {"mass": 1, "position": [0, 0], "velocity": [0, 0]},
            {"mass": 1, "position": [1, 0, 0], "velocity": [0, 0, 0]},
        ]})


def test_json_syntax_error(tmp_path):
    f = tmp_path / "bad.json"
    f.write_text("{ not json")
    with pytest.raises(ValueError, match="not valid JSON"):
        load_system(f)


def test_json_defaults(tmp_path):
    f = tmp_path / "s.json"
    f.write_text(json.dumps({"bodies": [{"mass": 1, "position": [0, 0], "velocity": [0, 0]}]}))
    s = load_system(f)
    assert (s.G, s.dt, s.final_time, s.softening) == (1.0, 0.01, 5.0, 0.0)
    assert s.names == ["body 0"]
