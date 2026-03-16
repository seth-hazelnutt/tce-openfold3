import pytest

from tce_openfold3.cli.score import main
from tce_openfold3.scoring import score_structure


def test_score_returns_dict():
    assert isinstance(score_structure("dummy.pdb"), dict)


def test_score_has_required_keys():
    scores = score_structure("dummy.cif")
    assert set(scores) == {"global_plddt", "per_residue_plddt", "ranking_score"}


def test_cli_help_exits_zero(monkeypatch):
    monkeypatch.setattr("sys.argv", ["tce-of3-score", "--help"])
    with pytest.raises(SystemExit) as excinfo:
        main()
    assert excinfo.value.code == 0


def test_cli_missing_input_exits_nonzero(monkeypatch):
    monkeypatch.setattr("sys.argv", ["tce-of3-score", "--output", "scores.json"])
    with pytest.raises(SystemExit) as excinfo:
        main()
    assert excinfo.value.code != 0
