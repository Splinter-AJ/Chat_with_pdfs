
### Stage 1 — Task 1: PDF Loader

**Test document:** Lessons and Exercises.pdf

| Measurement                       | Result |
| --------------------------------- | -----: |
| Total pages                       |     31 |
| Total characters                  | 48,271 |
| Estimated tokens (characters / 4) | 12,067 |
| Empty pages                       |      0 |

**Observations:**

- PyMuPDF successfully extracted readable text from all 31 pages.
- Page numbers are stored starting from 1 to match PDF viewers.
- Empty pages are preserved as `(page_number, "")` rather than removed.
- The PDF is closed automatically using a context manager.

**Design decisions:**

- Return a list of tuples to preserve the relationship between page numbers and extracted text.
- Preserve empty pages so original page numbering remains intact and scanned pages can be identified for possible OCR processing.
- Use a context manager to release PDF resources.
- Allow exceptions to propagate so the calling application can decide how to handle failures.

**Token estimate limitation:** Dividing characters by four gives only a rough estimate. Actual token counts depend on the tokenizer and document content.
