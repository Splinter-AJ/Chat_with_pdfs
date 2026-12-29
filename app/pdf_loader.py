
from pathlib import Path

import pymupdf


def load_pdf(pdf_path: str | Path) -> list[tuple[int, str]]:
    """
    Extract text from a PDF and return (page_number, page_text) pairs.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        ValueError: If the document is not a PDF or requires a password.
        pymupdf.FileDataError: If the document contains invalid or corrupted data.
    """
    pages = []

    with pymupdf.open(pdf_path) as doc:

        if not doc.is_pdf:
            raise ValueError("The provided file is not a PDF.")

        if doc.needs_pass:
            raise ValueError("The PDF is password-protected.")

        for page_number, page in enumerate(doc, start=1):
            page_text = page.get_text()
            pages.append((page_number, page_text))

    return pages


if __name__ == "__main__":
    pdf_path = Path("data") / "Lessons and Exercises.pdf"

    pages = load_pdf(pdf_path)

    total_characters = sum(len(text) for _, text in pages)
    empty_pages = sum(1 for _, text in pages if not text.strip())

    print(f"Total pages: {len(pages)}")
    print(f"Total characters: {total_characters}")
    print(f"Estimated tokens: {total_characters // 4}")
    print(f"Empty pages: {empty_pages}")

    if pages:
        print("\nFirst page preview:")
        print(pages[0][1][:200])
