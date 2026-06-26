import pypdf

def add_watermark(watermark_file, input_file):
    source_path = './files/'
    dest_path = './modified_files/'
    stamp = pypdf.PdfReader(source_path + watermark_file).pages[0]
    writer = pypdf.PdfWriter(clone_from=source_path + input_file)
    for page in writer.pages:
        page.merge_page(stamp, over=False)

    writer.write(dest_path + 'watermark.pdf')

add_watermark('wtr.pdf', 'twopage.pdf')