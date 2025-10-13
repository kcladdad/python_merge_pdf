from pypdf import PdfWriter

def merge_pdfs(pdf_list, output_file):
    if not pdf_list:
        print("No PDF files provided to merge.")
        return False

    merger = PdfWriter()
    try:
        for pdf in pdf_list:
            merger.append(pdf)
        merger.write(output_file)
        merger.close()
        print(f"Merged PDF saved as: {output_file}")
        return True
    except Exception as e:
        print(f"Error during merging: {e}")
        return False

if __name__ == "__main__":
    try:
        n = int(input("How many PDFs do you want to merge? "))
        pdfs = [input(f"Enter the name of PDF file {i+1}: ") for i in range(n)]
        output = input("Enter the output file name (e.g., merged.pdf): ")
        merge_pdfs(pdfs, output)
    except ValueError:
        print("Please enter a valid number.")