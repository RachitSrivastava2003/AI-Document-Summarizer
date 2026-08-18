from pathlib import Path
import pymupdf as fitz
from langchain_core.documents import Document

#in this phase i use pymupdf to fetch text from pdf  and then convert into document object of langcgaun by using langchain document from langain core functionality

def loading_Stage():

    pdf_files = list(Path("Documents").glob("*.pdf"));
    if not pdf_files:
        raise FileNotFoundError("No PDF file found in the document folder");

    pdf_file = pdf_files[1];

    pages = fitz.open(pdf_file);

    Documents = [];

    for page_number,page in enumerate(pages):
        text = page.get_text();
        if(text.strip()):
            Documents.append(
                Document(
                    page_content = text,
                    metadata = {
                        "page_number" : page_number+1,
                        "source": pdf_file.name
                    }
                )
            )

    pages.close();

    return Documents;



