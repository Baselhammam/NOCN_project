import sys
from weasyprint import HTML

if len(sys.argv) < 3:
    print('Usage: python html_to_pdf.py input.html output.pdf')
    sys.exit(1)

input_html = sys.argv[1]
output_pdf = sys.argv[2]

HTML(input_html).write_pdf(output_pdf)
print(f'Converted {input_html} -> {output_pdf}')
