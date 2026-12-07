"""Run summaries: the small JSON file saved after every simulation run.

Anything that looks at results later (plots, the UI, comparing runs) reads
this file instead of poking at simulator internals. That's the "results
schema contract" from Milestone 2.5 in docs/roadmap.md, which is why the
format carries a version number.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path

SCHEMA_VERSION = "0.1"


@dataclass
class RunSummary:
    q_limit_pa: float    # max dynamic pressure the vehicle is allowed (Pa)
    g_limit: float       # max acceleration allowed, in g's
    q_max_pa: float      # max dynamic pressure the run actually hit (Pa)
    g_max: float         # max acceleration the run actually hit, in g's
    description: str = ""
    schema_version: str = SCHEMA_VERSION

    def __post_init__(self) -> None:
        for name in ("q_limit_pa", "g_limit", "q_max_pa", "g_max"):
            value = getattr(self, name)
            if value < 0:
                raise ValueError(f"{name} can't be negative (got {value})")

    @property
    def failure_reasons(self) -> list[str]:
        """Plain-English reasons the run broke a limit. Empty means it passed."""
        reasons = []
        if self.q_max_pa > self.q_limit_pa:
            reasons.append(f"max-q {self.q_max_pa:.0f} Pa is over the {self.q_limit_pa:.0f} Pa limit")
        if self.g_max > self.g_limit:
            reasons.append(f"max acceleration {self.g_max:.2f} g is over the {self.g_limit:.2f} g limit")
        return reasons

    @property
    def passed(self) -> bool:
        # Worked out from the numbers instead of typed in by hand,
        # so a summary can't say "passed" while breaking a limit.
        return not self.failure_reasons

    def to_dict(self) -> dict:
        data = {"schema_version": self.schema_version}
        data.update({k: v for k, v in asdict(self).items() if k != "schema_version"})
        data["passed"] = self.passed
        data["failure_reasons"] = self.failure_reasons
        return data

    @classmethod
    def from_dict(cls, data: dict) -> RunSummary:
        version = data.get("schema_version")
        if version != SCHEMA_VERSION:
            raise ValueError(f"summary uses schema_version {version!r}, this code reads {SCHEMA_VERSION!r}")
        # "passed" and "failure_reasons" are recalculated, not trusted from the file
        return cls(
            q_limit_pa=float(data["q_limit_pa"]),
            g_limit=float(data["g_limit"]),
            q_max_pa=float(data["q_max_pa"]),
            g_max=float(data["g_max"]),
            description=data.get("description", ""),
        )

    def save(self, runs_dir: str | Path = "runs", now: datetime | None = None) -> Path:
        """Write summary.json into a new run folder and return that folder."""
        folder = new_run_folder(runs_dir, now)
        (folder / "summary.json").write_text(json.dumps(self.to_dict(), indent=2))
        return folder

    @classmethod
    def load(cls, run_folder: str | Path) -> RunSummary:
        """Read summary.json back from a run folder."""
        data = json.loads((Path(run_folder) / "summary.json").read_text())
        return cls.from_dict(data)


def new_run_folder(runs_dir: str | Path = "runs", now: datetime | None = None) -> Path:
    """Make a fresh folder like runs/2026-12-03_14-05-09.

    The year-month-day order means the folders sort by time, and there are no
    spaces in the name. If two runs start in the same second, the second one
    gets _2 (then _3...) instead of overwriting the first.
    """
    now = now or datetime.now()
    base = Path(runs_dir) / now.strftime("%Y-%m-%d_%H-%M-%S")
    folder, n = base, 2
    while folder.exists():
        folder = base.with_name(f"{base.name}_{n}")
        n += 1
    folder.mkdir(parents=True)
    return folder
