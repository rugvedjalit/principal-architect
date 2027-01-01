# KB: Files: Images, PDF, Office Files, Video, 3D & Medical Images

*How to store and serve each kind of file is in `references/data-kinds.md`. This table is only the tools.*
*Official links, licences and releases are machine-checked by `scripts/refresh_kb.py` (dates in `kb/facts.json`). Use locally via `scripts/lookup_kb.py --domain files`.*

## 1. Images
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **sharp** | Image library (Node) | Resize, convert to WebP/AVIF, remove hidden photo data | Open Source | **Apache-2.0** (built on libvips, LGPL: fine as a normal library) |
| **Pillow** | Image library (Python) | Resize, rotate, thumbnails, watermarks | Open Source | **MIT-CMU** (permissive). Limit pixel size: a tiny file can unpack to gigabytes |
| **imgproxy / Thumbor** | Resize-on-request server | One original, any size asked by the page, cached by a CDN | Open Source + Paid | **Apache-2.0** (imgproxy) / **MIT** (Thumbor). Sign the addresses or strangers can overload it |
| **Cloudflare Images / ImageKit / Cloudinary** | Managed image service | Resizing and delivery without your own server | Free Tier + Paid | Proprietary SaaS (keep your own original files, so you can leave) |

## 2. Make and Change PDF
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Gotenberg** | PDF server (HTML, Office to PDF) | Invoices, certificates and Word files to PDF through one API | Open Source | **MIT** (runs Chromium and LibreOffice: give it about 1 GB memory and no internet access) |
| **WeasyPrint** | PDF library (Python) | Invoices, tickets, reports from HTML and CSS without a browser | Open Source | **BSD-3** (no JavaScript in the page) |
| **Typst** | Document language and compiler | Thousands of certificates or statements very fast | Open Source | **Apache-2.0** (own layout language) |
| **Playwright (Chromium print)** | Browser to PDF | The PDF must look exactly like the web page, all Indian scripts | Open Source | **Apache-2.0** (install the fonts; run few at the same time) |
| **Apache PDFBox / pypdf / qpdf** | PDF editing | Join, split, fill forms, encrypt, read text | Open Source | **Apache-2.0** (PDFBox, qpdf) / **BSD** (pypdf) |
| **PDF.js** | PDF viewer in the browser | Show a PDF inside the page | Open Source | **Apache-2.0** |
| **PyMuPDF / Ghostscript / iText** | PDF engines | Very fast reading, repair, print work, signatures | Open Source + Commercial | **⚠️ AGPLv3 or paid licence.** In a closed product use PDFBox, pypdf or qpdf instead |
| **veraPDF** | PDF/A checker | Prove a long-term archive file follows PDF/A | Open Source | **⚠️ GPLv3 or MPL-2.0** (your choice: take MPL) |

## 3. Read Text From Scans and Documents (OCR)
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **Tesseract / OCRmyPDF** | OCR | Printed text in 100+ languages; make scanned PDFs searchable | Open Source | **Apache-2.0** (Tesseract) / **MPL-2.0** (OCRmyPDF; it may use Ghostscript, AGPL). Weak on handwriting |
| **PaddleOCR** | OCR and layout | Tables, forms, many languages, better on photos | Open Source | **Apache-2.0** (a graphics card helps) |
| **Docling / Apache Tika** | Document to text | PDF, Word and slides to clean text for search or AI | Open Source | **MIT** (Docling) / **Apache-2.0** (Tika). Run apart from the main app: bad files crash parsers |
| **Google Document AI / AWS Textract / Azure Document Intelligence** | Managed OCR | Invoices, identity cards, handwriting without own models | Paid | Proprietary SaaS, priced per page. Private documents leave your server: check the law and the region first |

## 4. Excel, Word and Signing
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **openpyxl / ExcelJS** | Excel files | Import and export .xlsx in Python or Node | Open Source | **MIT** (ExcelJS had no release since 2024; read big files row by row; cells starting with = + - @ can run formulas: escape them) |
| **LibreOffice (headless)** | Office converter | Word, Excel and slides to PDF | Open Source | **MPL-2.0** (some parts also under GPL/LGPL; one conversion at a time per process) |
| **Collabora Online / ONLYOFFICE** | Edit Office files in the browser | Shared documents inside your app | Open Source + Paid | **MPL-2.0** (Collabora) / **⚠️ AGPLv3** (ONLYOFFICE) |
| **DocuSeal / Documenso** | Document signing | Send, sign and store agreements on your own server | Open Source + Paid | **⚠️ AGPLv3** (both). A drawn signature is weaker proof than a certificate or Aadhaar eSign: ask a lawyer |

## 5. Video and Audio
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **FFmpeg** | Video and audio converter | Make phone-friendly sizes, HLS parts, thumbnails, sound from video | Open Source | **⚠️ LGPL-2.1, or GPL when built with some codecs** (running it as a separate program is fine for most apps). Needs its own worker |
| **hls.js / Video.js** | Video player in the browser | Play video that adapts to slow internet | Open Source | **Apache-2.0** |
| **Cloudflare Stream / Bunny Stream / Mux** | Managed video | Upload once; converting, storage and playing are done for you | Paid | Proprietary SaaS, priced by minutes. Usually cheaper than your own converter below thousands of hours |
| **MediaMTX** | Camera and live video server | Read CCTV (RTSP) and show it in a browser | Open Source | **MIT** (never open cameras directly to the internet) |
| **Whisper / whisper.cpp** | Speech to text | Subtitles and notes from sound, many languages | Open Source | **MIT** (test with your own accents and noise first) |

## 6. Safe Uploads
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **tus (tusd) / Uppy** | Upload that continues after a break | Large files on weak mobile internet | Open Source | **MIT** |
| **ClamAV** | Virus scanner | Check files that strangers upload before anyone opens them | Open Source | **⚠️ GPLv2** (run as a separate service; needs about 2 GB memory) |
| **Magika / ExifTool** | Real file type, hidden photo data | Detect a program renamed to .jpg; remove place and phone details | Open Source | **Apache-2.0** (Magika) / **⚠️ GPL or Artistic** (ExifTool) |

## 7. 3D, Building Plans and Medical Images
| Name | Type | Main Use | Open Source / Paid | License & Gotcha |
|---|---|---|---|---|
| **three.js / model-viewer** | 3D in the browser | Products and rooms in 3D (glTF files) | Open Source | **MIT** (three.js) / **Apache-2.0** (model-viewer) |
| **That Open Engine (IFC)** | Building models in the browser | Open and measure BIM/IFC files | Open Source | **MIT** |
| **Potree** | Point clouds in the browser | Laser scans and drone surveys | Open Source | **BSD-2** |
| **Orthanc** | Medical image server (DICOM) | Receive and keep X-ray, CT and MRI from machines | Open Source | **⚠️ GPLv3** (some plugins AGPL). Use through its web API |
| **OHIF Viewer / dcm4chee** | Medical image viewer and archive | Show scans in the browser; hospital-size archive | Open Source | **MIT** (OHIF) / **MPL** (dcm4chee). Not certified for diagnosis by itself |
