from pypdf import PdfWriter

def merge_pdfs():
    merger = PdfWriter()
    
    n = int(input("How many pdf you want to merge :"))
    pdfs = []

    for i in range (0,n):
        
        pdf_name=input(f"Enter your pdf file name here {i+1}: ")
        pdfs.append(pdf_name)
        
    for pdf in pdfs:
        merger.append(pdf)

    merger.write("merged-pdf.pdf")
    merger.close()

    return True

if __name__ == "__main__":
    merge_pdfs()