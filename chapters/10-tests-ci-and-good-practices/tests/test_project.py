import duckdb
import yaml

from conftest import ROOT


def test_duckdb_version_is_pinned():
    pins = (ROOT / "requirements.txt").read_text().split()
    assert f"duckdb=={duckdb.__version__}" in pins


def test_ci_runs_build_and_tests():
    ci = yaml.safe_load((ROOT / ".github/workflows/ci.yml").read_text())
    steps = [s.get("run") for s in ci["jobs"]["test"]["steps"]]
    assert steps[-2:] == ["python build.py", "python -m pytest -q"]
