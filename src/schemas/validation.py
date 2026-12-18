from pydantic import BaseModel
from typing import Literal

from src.schemas.extraction import Metric


class Inconsistency(BaseModel):

    metric: str

    status: Literal[
        "inconsistent",
        "needs_review"
    ]

    first_metric: Metric
    second_metric: Metric

    reason: str


class ValidationReport(BaseModel):

    total_metrics: int
    inconsistencies: list[Inconsistency]