from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_all(folder: str = "data"):
    docs = []
    base = Path(folder)
    if not base.exists():
        return docs

    for path in sorted(base.iterdir()):
        if path.suffix.lower() == ".pdf":
            docs.extend(PyPDFLoader(str(path)).load())
        elif path.suffix.lower() in {".txt", ".md"}:
            docs.extend(TextLoader(str(path), encoding="utf-8").load())
    return docs
