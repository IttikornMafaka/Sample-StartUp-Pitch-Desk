import re

from langchain_core.documents import Document
from src.schemas.extraction import Metric


class EvidenceVerifier:

    def normalize_text(self, text: str) -> str:

        return re.sub(
            r"\s+",
            " ",
            text
        ).strip().casefold()

    def verify(
        self,
        metric: Metric,
        document: Document
    ) -> bool:

        source_text = self.normalize_text(
            document.page_content
        )

        evidence = self.normalize_text(
            metric.evidence
        )

        if not evidence:
            return False

        return evidence in source_text