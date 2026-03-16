def score_structure(structure_path: str) -> dict:
    del structure_path
    return {
        "global_plddt": 0.0,
        "per_residue_plddt": [],
        "ranking_score": 0.0,
    }
