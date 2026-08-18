import pymupdf as fitz;

filePath = "Documents/Wings_of_Resilience_APJ_Abdul_Kalam.pdf";

document = fitz.open(filePath);

print(f"Number of pages: {len(document)}");

for pageNumber , page in enumerate(document):
    print(f"---------------------PageNo: {pageNumber}-------------------------");
    print(f"Text: {page.get_text()}");
    print("\n\n\n");