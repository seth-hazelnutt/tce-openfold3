import argparse
import json
from pathlib import Path

from tce_openfold3.scoring import score_structure


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    scores = score_structure(args.input)
    output_path = Path(args.output)
    output_path.write_text(json.dumps(scores), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
