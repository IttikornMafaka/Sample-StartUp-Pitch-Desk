from pydantic import BaseModel

from src.schemas.extraction import ExtractionReport
from src.schemas.validation import ValidationReport


class AuditReport(BaseModel):

    file_name: str

    total_pages: int

    extraction_report: ExtractionReport

    validation_report: ValidationReport