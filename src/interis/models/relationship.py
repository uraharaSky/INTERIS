from datetime import date
from typing import Any

from pydantic import BaseModel, Field


class Relationship(BaseModel):
    """
    Represents a discovered relationship between two financial assets.
    """

    source: str = Field(..., min_length=1)
    target: str = Field(..., min_length=1)

    relationship_type: str = "unknown"
    direction: str = "bidirectional"

    period_start: date | None = None
    period_end: date | None = None

    evidence: dict[str, Any] = Field(default_factory=dict)

    confidence: float | None = Field(
        default=None,
        ge=0.0,
        le=1.0,
    )

    def __str__(self) -> str:
        return (
            f"{self.source} → {self.target} "
            f"({self.relationship_type})"
        )