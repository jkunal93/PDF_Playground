import pypdf

def rotate_pdf(filename):
    with open(f'./files/{filename}', 'rb') as file:
        reader = pypdf.PdfReader(file)
        # print(reader.get_num_pages())
        page = reader.get_page(0)
        print(page)
        page.rotate(-90)
        writer = pypdf.PdfWriter()
        writer.add_page(page)
        with open('./modified_files/rotate.pdf', 'wb') as file2:
            writer.write(file2)

rotate_pdf('dummy.pdf')