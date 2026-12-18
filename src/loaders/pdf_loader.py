from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


class PDFLoader:

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def validate_file(self) -> None:

        if not self.file_path.exists():
            raise FileNotFoundError("File not found")

        if not self.file_path.is_file():
            raise ValueError("Path is not a file")

        if self.file_path.suffix.lower() != ".pdf":
            raise ValueError("Only PDF files are supported")

    def load_pdf(self) -> list[Document]:

        self.validate_file()

        loader = PyPDFLoader(
            file_path=str(self.file_path),
            mode="page"
        )

        documents = loader.load()

        return documents