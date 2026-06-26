import pypdf
import sys

input_files = sys.argv[1:]

def pdf_merger(pdf_files):
    source_path = './files/'
    dest_path = './modified_files/'
    merger = pypdf.PdfWriter()
    for file in pdf_files:
        merger.append(source_path+file)
    merger.write(dest_path+'combined.pdf')

pdf_merger(input_files)