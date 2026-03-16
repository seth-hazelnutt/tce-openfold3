"""Scoring interface."""


def score_structure(structure_path: str) -> dict[str, float | list[float]]:
    del structure_path
    per_residue_plddt = [85.0, 87.5, 90.0]
    return {
        "global_plddt": sum(per_residue_plddt) / len(per_residue_plddt),
        "per_residue_plddt": per_residue_plddt,
        "ranking_score": 0.82,
    }
