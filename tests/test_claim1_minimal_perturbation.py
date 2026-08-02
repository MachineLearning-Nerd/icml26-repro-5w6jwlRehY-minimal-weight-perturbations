import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from claim1_minimal_perturbation import fixture


def test_closed_form_matches_independent_constrained_least_squares():
    r = fixture(17)
    assert r["residual"] < 1e-10
    assert r["cross_error"] < 1e-10
    assert r["rank_z"] == 4


def test_wrong_formula_and_infeasible_rank_deficient_control_fail():
    r = fixture(18)
    assert r["wrong_residual"] > 1e-3
    assert r["rank_z_def"] < r["rank_z"]
    assert r["rank_def_residual"] > 1e-3
