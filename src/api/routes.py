from pathlib import Path
from tempfile import TemporaryDirectory
import logging

from fastapi import APIRouter, UploadFile, File, HTTPException
from pypdf.errors import PdfReadError

from src.config.llm import get_llm
from src.pipelines.audit_pipeline import AuditPipeline
from src.schemas.report import AuditReport


router = APIRouter()

MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post("/audit", response_model=AuditReport)
def audit_pdf(file: UploadFile = File(...)) -> AuditReport:

    filename = Path(file.filename or "").name

    try:

        # 1. Validate file extension
        if not filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are supported"
            )

        # 2. Read file
        content = file.file.read(MAX_FILE_SIZE + 1)

        # 3. Validate file size
        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File size exceeds 10 MB"
            )

        # 4. Validate PDF header
        if not content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file"
            )

        # 5. Create temporary file
        with TemporaryDirectory() as temp_dir:

            file_path = Path(temp_dir) / "upload.pdf"

            file_path.write_bytes(content)

            # 6. Initialize LLM
            llm = get_llm()

            # 7. Initialize Pipeline
            pipeline = AuditPipeline(llm=llm)

            # 8. Run Pipeline
            report = pipeline.run(str(file_path))

            report.file_name = filename

            # 9. Return Audit Report
            return report

    except HTTPException:
        raise

    except PdfReadError:
        raise HTTPException(
            status_code=422,
            detail="Unable to read PDF file"
        )

    except Exception:
        logging.exception("Audit pipeline failed")

        raise HTTPException(
            status_code=500,
            detail="Audit processing failed"
        )

    finally:
        file.file.close()