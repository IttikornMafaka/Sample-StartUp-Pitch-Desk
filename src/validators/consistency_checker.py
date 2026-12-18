from itertools import combinations

from src.schemas.extraction import Metric, ExtractionReport
from src.schemas.validation import Inconsistency, ValidationReport


class ConsistencyChecker:

    def compare_metrics(
        self,
        first: Metric,
        second: Metric
    ) -> Inconsistency | None:

        # 1. Different metric types
        if first.metric != second.metric:
            return None

        # 2. Same numerical value
        if first.value == second.value:
            return None

        # 3. Evidence verification
        if not first.evidence_verified or not second.evidence_verified:

            return Inconsistency(
                metric=first.metric,
                status="needs_review",
                first_metric=first,
                second_metric=second,
                reason="Source evidence could not be verified."
            )

        # 4. Different known periods
        if first.period and second.period:
            if first.period != second.period:
                return None

        # 5. Different known currencies
        if first.currency and second.currency:
            if first.currency != second.currency:
                return None

        # 6. Different known reporting statuses
        if first.status != "unknown" and second.status != "unknown":
            if first.status != second.status:
                return None

        # 7. Check missing context
        monetary_metrics = {
            "revenue",
            "arr",
            "mrr",
            "funding_ask"
        }

        missing_context = (
            not first.period
            or not second.period
            or (
                first.metric != "funding_ask"
                and (
                    first.status == "unknown"
                    or second.status == "unknown"
                )
            )
            or (
                first.metric in monetary_metrics
                and (not first.currency or not second.currency)
            )
        )

        if missing_context:

            return Inconsistency(
                metric=first.metric,
                status="needs_review",
                first_metric=first,
                second_metric=second,
                reason="Different values with incomplete context."
            )

        # 8. Inconsistency detected
        return Inconsistency(
            metric=first.metric,
            status="inconsistent",
            first_metric=first,
            second_metric=second,
            reason="Different values under the same context."
        )

    def validate(self,report: ExtractionReport) -> ValidationReport:

        inconsistencies: list[Inconsistency] = []

        for first, second in combinations(report.metrics, 2):

            result = self.compare_metrics(first, second)

            if result is not None:
                inconsistencies.append(result)

        return ValidationReport(
            total_metrics=len(report.metrics),
            inconsistencies=inconsistencies
        )