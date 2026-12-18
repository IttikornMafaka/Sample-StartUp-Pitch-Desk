import re

from src.schemas.extraction import Metric


class PeriodNormalizer:

    MONTHS = {
        "jan": "01",
        "feb": "02",
        "mar": "03",
        "apr": "04",
        "may": "05",
        "jun": "06",
        "jul": "07",
        "aug": "08",
        "sep": "09",
        "oct": "10",
        "nov": "11",
        "dec": "12"
    }

    def normalize(self, metric: Metric) -> Metric:

        evidence = metric.evidence

        # Fiscal year (FY2025)
        fiscal_years = re.findall(
            r"\bFY\s*(\d{4})\b",
            evidence,
            re.IGNORECASE
        )

        # Month and year (Dec 2025)
        months = re.findall(
            r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
            r"[a-z]*\s+(\d{4})\b",
            evidence,
            re.IGNORECASE
        )

        periods = {
            f"FY{year}"
            for year in fiscal_years
        }

        periods.update(
            f"{year}-{self.MONTHS[month.lower()]}"
            for month, year in months
        )

        if metric.metric == "funding_ask":
            return metric

        # Normalize only when one unambiguous period exists
        if len(periods) == 1:
            metric.period = periods.pop()

        return metric