from pathlib import Path
from pypdf import PdfReader
from docx import Document
from openpyxl import load_workbook

SUPPORTED_EXTENSIONS = ['.pdf','.docx','.xlsx']

def extract_pdf(path:Path) -> str:
    """ extract text from a PDF file """
    reader = PdfReader(path) 

    pages = []

    for page in reader.pages:
        pages.append(page.extract_text())

    return "\n".join(pages)

def extract_docx(path:Path) -> str:
    """extract text from a DOCX file"""
    document = Document(path)
    paragraphs = [paragraph.text.strip() 
                  for paragraph in document.paragraphs
                  if paragraph.text.strip()]
    return "\n".join(paragraphs)

def extract_xlsx(path:Path) -> str:
    """Convert spreadsheet content into searchable text"""
    workbook = load_workbook(filename=path,
                             read_only=True,
                             data_only=True)
    rows=[]
    for worksheet in workbook.worksheets:
        rows.append(f"sheet:{worksheet.title}")

        for row in worksheet.iter_rows(values_only=True):
            values=[
                str(value).strip()
                for value in row
                if value is not None
            ]
            if values:
                rows.append("|".join(values))
    return "\n".join(rows)

def extract_text(path:Path) ->str:
    """Extract text based on file extension"""
    extension = path.suffix.lower()
    if extension == '.pdf':
        return extract_pdf(path)
    elif extension == '.docx':
        return extract_docx(path)
    elif extension == '.xlsx':
        return extract_xlsx(path)
    else:
        raise ValueError(f"Unsupported file extension: {extension}")

def load_document(data_directory:Path) ->str:
    """Load all supported documents recursively"""
    data_path=Path(data_directory)
    documents=[]

    for path in data_path.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue
        text=extract_text(path)

        relative_path=path.relative_to(data_path)

        department=relative_path.parts[0]

        documents.append({
            "text": text,
            "source":str(relative_path),
            "department":department,
            "file_type":path.suffix.lower().replace(".",""),

        })
    return documents