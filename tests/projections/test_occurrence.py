from pathlib import Path

import pytest

from boa_restrictor.projections.occurrence import Occurrence


def test_occurrence_accepts_keyword_arguments():
    occurrence = Occurrence(
        rule_id="PBR001",
        rule_label="Example rule.",
        filename="example.py",
        file_path=Path("/path/to/example.py"),
        identifier="example",
        line_number=1,
    )

    assert occurrence.rule_id == "PBR001"
    assert occurrence.line_number == 1


def test_occurrence_rejects_positional_arguments():
    with pytest.raises(TypeError):
        Occurrence(
            "PBR001",
            "Example rule.",
            "example.py",
            Path("/path/to/example.py"),
            "example",
            1,
        )
