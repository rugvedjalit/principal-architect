# Where, when and why: files-images-documents

One row for each tool in [`../files-images-documents.md`](../files-images-documents.md), which has the use, the price and the licence.

## 1. Images

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **sharp** | Upload step of Node.js apps | Every app that takes photos | Much faster than older Node tools and removes hidden data |
| **Pillow** | Upload step of Python apps | Python apps with photos | The normal Python choice, easy; slower than sharp for very many photos |
| **imgproxy / Thumbor** | Between file storage and CDN | Pages need many sizes of each photo | Keep one original only; sharp is simpler for a few fixed sizes |
| **Cloudflare Images / ImageKit / Cloudinary** | Shops and media sites | Nobody should run picture servers | Cutting, formats and delivery in one; costs more than sharp plus CDN |

## 2. Make and Change PDF

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Gotenberg** | Small service beside your app | HTML, Word and Excel must all become PDF | One service for all kinds; heavier than WeasyPrint |
| **WeasyPrint** | Python apps, invoices and tickets | The layout is HTML and CSS without JavaScript | Light, no browser needed; Gotenberg when the page needs JavaScript |
| **Typst** | Jobs that print thousands of papers | Many certificates or statements at once | Far faster than a browser; you must learn its layout language |
| **Playwright (Chromium print)** | Node or Python apps | The PDF must look exactly like the screen, also in Hindi or Marathi | Best text and layout; uses more memory than WeasyPrint |
| **Apache PDFBox / pypdf / qpdf** | Java (PDFBox), Python (pypdf), command line (qpdf) | You change existing PDFs | Free licences, unlike iText or PyMuPDF; slower |
| **PDF.js** | Web page | The user should read a PDF without downloading it | Same look in every browser; the simple browser view is enough for links |
| **PyMuPDF / Ghostscript / iText** | Print shops, heavy PDF work | The free tools are proven too slow or miss a function | More functions and speed; licence forces payment in closed products |
| **veraPDF** | Archives, courts, government | The law asks for PDF/A | The reference checker for this standard; not needed otherwise |

## 3. Read Text From Scans and Documents (OCR)

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **Tesseract / OCRmyPDF** | Scanned letters and books | Clean printed text | Free and runs at home, data stays with you; weak with handwriting |
| **PaddleOCR** | Photos of bills, forms, tables | Tesseract makes too many mistakes | Better with tables and crooked photos; needs more computer power |
| **Docling / Apache Tika** | Before search or AI | Many file types must become text | One tool for all types; Docling keeps tables better, Tika knows more formats |
| **Google Document AI / AWS Textract / Azure Document Intelligence** | Invoices, identity papers, handwriting | Accuracy matters more than price and papers may leave the house | Better with handwriting than free tools; price per page |

## 4. Excel, Word and Signing

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **openpyxl / ExcelJS** | Import and export in Python or Node | Users work with Excel | Real Excel files with formats; plain CSV is simpler when it is enough |
| **LibreOffice (headless)** | Service on the server | Office files must become PDF | Reads nearly every Office file for free; slow, one at a time |
| **Collabora Online / ONLYOFFICE** | Document systems, schools, offices | Several people edit the same file in your app | Files stay on your server, unlike Google Docs; needs a strong server |
| **DocuSeal / Documenso** | Contracts, consent forms | You send many papers to sign | No price per paper as with DocuSign; you look after the proof yourself |

## 5. Video and Audio

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **FFmpeg** | Background job after a video upload | You convert video or sound yourself | Can do nearly everything; a paid video service is easier for small teams |
| **hls.js / Video.js** | Web page with video | Videos are longer than a minute or the net is slow | Changes quality by itself, a plain video file cannot |
| **Cloudflare Stream / Bunny Stream / Mux** | Courses, media, product videos | You do not want to run converting servers | Upload and play; cheaper than own servers at small size |
| **MediaMTX** | Cameras in shops, farms, sites | Camera pictures must be seen in a browser | One small program for many camera types, and it can record; finding movement and raising alarms are up to you |
| **Whisper / whisper.cpp** | Calls, lectures, dictation | Sound may not leave the house, or volume is large | Free and many languages; paid services are faster live |

## 6. Safe Uploads

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **tus (tusd) / Uppy** | Upload of videos and large files | Uploads break on phones | Goes on where it stopped, a normal upload starts again |
| **ClamAV** | Upload step | Strangers send files that staff will open | Free and runs at home; finds known viruses only |
| **Magika / ExifTool** | Upload step | You must be sure what a file really is, or remove photo place data | Looks at the content, not at the name |

## 7. 3D, Building Plans and Medical Images

| Name | Where to use | When to use | Why, and what is better or worse than the others |
|---|---|---|---|
| **three.js / model-viewer** | Shops, museums, planning | People should turn and see an object | model-viewer is a few lines, three.js can do everything |
| **That Open Engine (IFC)** | Building companies | Plans come as IFC from Revit or ArchiCAD | Opens building models in the browser without paid viewers |
| **Potree** | Survey and drone companies | Scans have millions of points | Shows them in a browser without special programs |
| **Orthanc** | Clinics and labs | Machines send X-ray, CT or MRI pictures | Small and quick to start; dcm4chee is for large hospitals |
| **OHIF Viewer / dcm4chee** | Clinics (OHIF, shows pictures), large hospitals (dcm4chee, stores them) | Doctors must see scans in the browser, or a hospital needs an archive | Free, unlike most hospital products, and often used together; not certified for diagnosis by themselves |
