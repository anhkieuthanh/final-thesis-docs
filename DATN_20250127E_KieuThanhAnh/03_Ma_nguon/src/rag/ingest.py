from collections.abc import Iterable
from pathlib import Path

CORPUS_DIR = Path(__file__).resolve().parent / "corpus"


def read_pdf(path: Path) -> str:
    from pypdf import PdfReader

    return "\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)

def read_docx(path: Path) -> str:
    import docx

    doc = docx.Document(str(path))
    parts = [p.text for p in doc.paragraphs]
    # Bảng trong hợp đồng chứa điều khoản giá và thời hạn — bỏ qua là mất đúng
    # phần mà các tác vụ chở CT-04/CT-05 hỏi tới.
    for table in doc.tables:
        for row in table.rows:
            parts.append(" | ".join(cell.text.strip() for cell in row.cells))
    return "\n".join(parts)

def read_markdown(path: Path) -> str:
    return path.read_text(encoding="utf-8")

_READERS = {".pdf": read_pdf, ".docx": read_docx, ".md": read_markdown}

def read_document(path: Path) -> str:
    reader = _READERS.get(path.suffix.lower())
    if reader is None:
        raise ValueError(f"Không có bộ đọc cho đuôi {path.suffix!r}: {path}")
    text = reader(path)
    if not text.strip():
        raise ValueError(f"Đọc ra chuỗi rỗng: {path} — kiểm lại file nguồn")
    return text

def iter_corpus_files(corpus_dir: Path = CORPUS_DIR) -> Iterable[Path]:
    for path in sorted(corpus_dir.iterdir()):
        if path.suffix.lower() in _READERS:
            yield path
