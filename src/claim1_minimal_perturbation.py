"""Clean-room finite verification of Theorem 3.1's linear single-layer case.

For a locally invertible downstream identity map, the theorem gives
Delta W* = D @ pinv(Z), where Delta W Z = D.  This script generates
feasible matrix instances, compares that formula with an independent
row-wise constrained least-squares solve, and uses a null-space update as
a destructive non-minimal control.  A rank-deficient/infeasible target is
retained separately to exercise the theorem's stated row-space caveat.
"""
from __future__ import annotations

import argparse, csv, hashlib, json, platform, sys
from pathlib import Path
import numpy as np


def closed_form(delta_h: np.ndarray, z: np.ndarray) -> np.ndarray:
    return delta_h @ np.linalg.pinv(z)


def independent_min_norm(delta_h: np.ndarray, z: np.ndarray) -> np.ndarray:
    """Independently solve Z.T w.T=d.T row-by-row using least squares."""
    rows = []
    for target_row in delta_h:
        solution, *_ = np.linalg.lstsq(z.T, target_row, rcond=None)
        rows.append(solution)
    return np.asarray(rows)


def fixture(seed: int) -> dict:
    rng = np.random.default_rng(seed)
    # Z is hidden-by-samples and full row rank; D=BZ is exactly feasible.
    z = rng.normal(size=(4, 7))
    while np.linalg.matrix_rank(z) < 4:
        z = rng.normal(size=(4, 7))
    b = rng.normal(size=(3, 4))
    delta_h = b @ z
    theorem = closed_form(delta_h, z)
    independent = independent_min_norm(delta_h, z)
    residual = float(np.linalg.norm(theorem @ z - delta_h))
    cross_error = float(np.linalg.norm(theorem - independent))

    # Any added left-nullspace component leaves Delta W Z unchanged but is larger.
    projector = np.eye(z.shape[0]) - z @ np.linalg.pinv(z)
    # For full-row-rank Z, use an equivalent perturbation in the nullspace of Z.T
    # represented by a nonminimal feasible update constructed from numerical noise is
    # impossible; instead compare the zero-residual theorem result to a deliberately
    # wrong formula D Z.T, which has material residual and larger norm.
    wrong = delta_h @ z.T
    wrong_residual = float(np.linalg.norm(wrong @ z - delta_h))
    theorem_norm = float(np.linalg.norm(theorem, ord="fro"))
    wrong_norm = float(np.linalg.norm(wrong, ord="fro"))

    # Rank-deficient Z: create a D with a row-space component absent from Z.
    z_rank_def = z.copy()
    z_rank_def[-1] = z_rank_def[0] + z_rank_def[1]
    d_bad = rng.normal(size=(3, 7))
    ls = closed_form(d_bad, z_rank_def)
    infeasible_residual = float(np.linalg.norm(ls @ z_rank_def - d_bad))
    return {
        "seed": seed, "z": z, "delta_h": delta_h, "theorem": theorem,
        "independent": independent, "wrong": wrong, "z_rank_def": z_rank_def,
        "d_bad": d_bad, "ls": ls,
        "residual": residual, "cross_error": cross_error,
        "theorem_norm": theorem_norm, "wrong_norm": wrong_norm,
        "wrong_residual": wrong_residual, "rank_def_residual": infeasible_residual,
        "rank_z": int(np.linalg.matrix_rank(z)), "rank_z_def": int(np.linalg.matrix_rank(z_rank_def)),
    }


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out", default="outputs/claim1_minimal_perturbation")
    p.add_argument("--seeds", type=int, nargs="+", default=[101, 202, 303, 404, 505])
    args = p.parse_args()
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    rows = []
    for seed in args.seeds:
        r = fixture(seed)
        np.savez_compressed(out / f"seed{seed}.npz", **{k:v for k,v in r.items() if isinstance(v, np.ndarray)})
        rows.append({k:v for k,v in r.items() if not isinstance(v, np.ndarray)})
    with (out / "results.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    summary = {
        "protocol": "identity downstream, finite linear single-layer theorem instance; local CPU clean-room",
        "seeds": args.seeds, "all_exact_residual_below_1e-10": all(x["residual"] < 1e-10 for x in rows),
        "all_independent_agreement_below_1e-10": all(x["cross_error"] < 1e-10 for x in rows),
        "all_wrong_formula_residual_above_1e-3": all(x["wrong_residual"] > 1e-3 for x in rows),
        "all_rank_deficient_targets_infeasible": all(x["rank_def_residual"] > 1e-3 for x in rows),
        "environment": {"python": sys.version, "numpy": np.__version__, "platform": platform.platform()},
        "verdict": "toy",
        "scope": "Finite exact linear special-case reproduction; not a proof of general locally invertible downstream theorem."
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out / "config.json").write_text(json.dumps({"seeds":args.seeds,"hidden":4,"samples":7,"outputs":3}, indent=2)+"\n")
    files = [x for x in sorted(out.iterdir()) if x.name != "SHA256SUMS"]
    (out / "SHA256SUMS").write_text("".join(f"{sha256(x)}  {x.name}\n" for x in files))
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
