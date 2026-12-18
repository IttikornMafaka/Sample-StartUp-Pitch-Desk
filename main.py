from pathlib import Path

from src.config.llm import get_llm
from src.pipelines.audit_pipeline import AuditPipeline


def main() -> None:

    # Project root directory
    base_dir = Path(__file__).resolve().parent

    # PDF file path
    file_path = base_dir / "data" / "pitch_desk.pdf"

    # Debug file path
    print(f"File path: {file_path}")
    print(f"File exists: {file_path.exists()}")

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Initialize LLM and Pipeline
    llm = get_llm()
    pipeline = AuditPipeline(llm=llm)

    # Run pipeline
    report = pipeline.run(str(file_path))

    # Convert to JSON
    json_report = report.model_dump_json(indent=4)

    print(json_report)

    # Save output
    output_dir = base_dir / "outputs"
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / "sample_output.json"
    output_path.write_text(json_report, encoding="utf-8")

    print(f"\nReport saved to: {output_path}")


if __name__ == "__main__":
    main()