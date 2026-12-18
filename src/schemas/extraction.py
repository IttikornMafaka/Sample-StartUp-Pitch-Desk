from pydantic import BaseModel, Field
from typing import Literal
from decimal import Decimal


class Metric(BaseModel):

    metric: Literal[
        "revenue",
        "arr",
        "mrr",
        "users",
        "active_users",
        "monthly_active_users",
        "daily_active_users",
        "registered_users",
        "paying_users",
        "funding_ask"
    ]
    value: Decimal = Field(ge=0)
    currency: str | None = None
    period: str | None = None
    status: Literal["actual", "projected", "unknown"] = "unknown"
    page: int = Field(ge=1)
    evidence: str
    evidence_verified: bool = False


class ExtractionReport(BaseModel):

    metrics: list[Metric]