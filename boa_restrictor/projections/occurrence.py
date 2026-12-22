import dataclasses
from pathlib import Path


@dataclasses.dataclass(kw_only=True)
class Occurrence:
    rule_id: str
    rule_label: str
    filename: str
    file_path: Path
    identifier: str | None
    line_number: int
