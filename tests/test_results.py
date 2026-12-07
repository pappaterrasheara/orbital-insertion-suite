"""Tests for the run-summary format. Run with:  python -m pytest"""

import json
from datetime import datetime

import pytest

from orbital_insertion_suite import SCHEMA_VERSION, RunSummary, new_run_folder


def make(q_max=30_000, g_max=3.0):
    return RunSummary(q_limit_pa=35_000, g_limit=4.0, q_max_pa=q_max, g_max=g_max, description="test")


def test_passes_inside_limits():
    s = make()
    assert s.passed
    assert s.failure_reasons == []


def test_exactly_at_the_limit_still_passes():
    assert make(q_max=35_000, g_max=4.0).passed


def test_fails_and_says_why():
    s = make(q_max=40_000, g_max=5.0)
    assert not s.passed
    assert len(s.failure_reasons) == 2
    assert "max-q" in s.failure_reasons[0]
    assert "acceleration" in s.failure_reasons[1]


def test_negative_values_are_rejected():
    with pytest.raises(ValueError):
        make(q_max=-1)


def test_save_and_load_round_trip(tmp_path):
    original = make(q_max=41_000)
    folder = original.save(tmp_path)
    assert RunSummary.load(folder) == original


def test_json_has_version_and_result(tmp_path):
    folder = make(g_max=4.5).save(tmp_path)
    data = json.loads((folder / "summary.json").read_text())
    assert data["schema_version"] == SCHEMA_VERSION
    assert data["passed"] is False
    assert data["failure_reasons"]


def test_other_schema_versions_are_refused():
    data = make().to_dict()
    data["schema_version"] = "9.9"
    with pytest.raises(ValueError):
        RunSummary.from_dict(data)


def test_folder_names_sort_by_time_and_have_no_spaces(tmp_path):
    folder = new_run_folder(tmp_path, datetime(2026, 3, 7, 9, 5, 2))
    assert folder.name == "2026-03-07_09-05-02"
    assert " " not in folder.name


def test_two_runs_in_the_same_second_dont_overwrite(tmp_path):
    t = datetime(2026, 3, 7, 9, 5, 2)
    first = new_run_folder(tmp_path, t)
    second = new_run_folder(tmp_path, t)
    assert first != second
    assert second.name == "2026-03-07_09-05-02_2"
