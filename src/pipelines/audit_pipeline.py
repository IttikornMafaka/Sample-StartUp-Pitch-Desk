from pathlib import Path
from langchain_core.language_models import BaseChatModel

from src.loaders.pdf_loader import PDFLoader
from src.extractors.metric_extractor import MetricExtractor
from src.validators.consistency_checker import ConsistencyChecker
from src.schemas.report import AuditReport


class AuditPipeline:

    def __init__(self, llm: BaseChatModel):

        self.extractor = MetricExtractor(llm=llm)
        self.checker = ConsistencyChecker()

    def run(self, file_path: str) -> AuditReport:

        # Step 1: Load PDF
        loader = PDFLoader(file_path)
        documents = loader.load_pdf()

        # Step 2: Extract Metrics
        extraction_report = self.extractor.extract(documents)

        # Step 3: Validate Metrics
        validation_report = self.checker.validate(
            extraction_report
        )

        # Step 4: Generate Final Report
        return AuditReport(
            file_name=Path(file_path).name,
            total_pages=len(documents),
            extraction_report=extraction_report,
            validation_report=validation_report
        )