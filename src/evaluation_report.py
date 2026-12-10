
"""Generate reproducible reports for synthetic detection evaluation."""

import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path

from src.evaluation import evaluate_scenarios
from src.version import VERSION


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATASET = ROOT / "data" / "evaluation_scenarios.json"
DEFAULT_OUTPUT = ROOT / "reports" / "evaluation_results.json"


def generate_report(dataset_path, output_path):
    """Evaluate a dataset and safely export a deterministic JSON report."""

    dataset_path = Path(dataset_path)
    output_path = Path(output_path)

    if dataset_path.resolve() == output_path.resolve():
        raise ValueError(
            "Dataset and output must be different files."
        )

    raw_data = dataset_path.read_bytes()

    dataset = json.loads(
        raw_data.decode("utf-8")
    )

    evaluation = evaluate_scenarios(dataset)

    report = {
        "report_schema_version": "1.0",
        "engine_version": VERSION,
        "dataset_sha256": hashlib.sha256(raw_data).hexdigest(),
        **evaluation,
    }

    payload = json.dumps(
        report,
        ensure_ascii=False,
        indent=2,
        sort_keys=True,
        allow_nan=False,
    ) + "\n"

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=output_path.parent,
            prefix=".evaluation-",
            suffix=".tmp",
            delete=False,
        ) as temporary:

            temporary_path = Path(temporary.name)
            temporary.write(payload)

        os.replace(
            temporary_path,
            output_path
        )

    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)

    return report


def main():
    parser = argparse.ArgumentParser(
        description="Generate a synthetic detection evaluation report."
    )

    parser.add_argument(
        "--dataset",
        type=Path,
        default=DEFAULT_DATASET
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT
    )

    args = parser.parse_args()

    report = generate_report(
        args.dataset,
        args.output
    )

    print(f"Report saved: {args.output}")
    print(f"Scenarios evaluated: {report['scenario_count']}")

    print(
        json.dumps(
            report["overall"],
            indent=2,
            ensure_ascii=False
        )
    )


if __name__ == "__main__":
    main()
