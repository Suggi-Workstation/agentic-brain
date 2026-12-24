# Sources: PDF Extraction Tools and Shared Skill

The source list of [pdf-extraction-tools.md](../pdf-extraction-tools.md).

Local deployment facts and test outcomes were verified on September 25, 2026. External sources below support interfaces, architectural descriptions and source identity; they are not substitutes for the local tests.

1. Ubuntu, [Poppler utility package files](https://packages.ubuntu.com/noble/amd64/poppler-utils/filelist). Confirms installed-command roles and standard executable locations, supplemented by local command execution.
2. Tesseract, [User Manual](https://tesseract-ocr.github.io/tessdoc/) and [command-line usage](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html). Recognition engine, language data, page segmentation and output formats.
3. OCRmyPDF, [Cookbook](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html), plus the installed `ocrmypdf --help`. Sidecar scope, redo/force behavior and PDFium rasterization.
4. Artifex, [PyMuPDF4LLM and PyMuPDF Layout architecture/licensing](https://pymupdf.io/blog/open-source-all-the-way-down-pymupdf4llm-goes-fully-agpl), [package documentation](https://pypi.org/project/pymupdf4llm/), and the installed CLI/API implementation. Vendor performance comparisons were not adopted as measured VPS results.
5. Docling, [document representation](https://docling-project.github.io/docling/concepts/docling_document/) and [installation](https://docling-project.github.io/docling/getting_started/installation/), supplemented by installed CLI help, downloaded artifacts and actual JSON output.
6. pdfplumber, [official repository and API documentation](https://github.com/jsvine/pdfplumber). Text geometry, table strategies, cropping, visual debugging and lack of built-in OCR.
7. Crocs, [DEF 14A filed April 23, 2026](https://investors.crocs.com/financial-information/sec-filings/sec-filings-details/default.aspx?FilingId=19364435) and its [linked PDF](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001334036/d8905d87-6797-435b-bcf1-75ce9bb86008.pdf). Selected original pages were rendered and compared with extracted output.
8. Downloaded Docling [Heron model card](https://huggingface.co/docling-project/docling-layout-heron) and [model bundle](https://huggingface.co/docling-project/docling-models). Model terms are separate from application code licensing.
9. OCRmyPDF, [PDF security limitations](https://ocrmypdf.readthedocs.io/en/latest/pdfsecurity.html). OCR does not provide a malicious-document security boundary.
