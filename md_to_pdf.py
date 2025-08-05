import sys
import os

try:
    import markdown
except ImportError:
    print("Please install the 'markdown' package: pip install markdown")
    sys.exit(1)

try:
    from weasyprint import HTML
except ImportError:
    print("Please install the 'weasyprint' package: pip install weasyprint")
    sys.exit(1)


def md_to_pdf(input_md, output_pdf):
    with open(input_md, 'r', encoding='utf-8') as f:
        md_text = f.read()
    # Remove ___ markers
    md_text = md_text.replace('___', '')
    # Replace \newpage with a unique marker
    PAGE_BREAK_MARKER = 'PAGEBREAKMARKER1234567890'
    md_text = md_text.replace('\\newpage', PAGE_BREAK_MARKER)
    # Convert Markdown to HTML
    html_text = markdown.markdown(md_text, extensions=['extra', 'toc'])
    # Replace marker with HTML page break
    html_text = html_text.replace(PAGE_BREAK_MARKER, '<div style="page-break-after:always;"></div>')
    # Convert HTML to PDF
    HTML(string=html_text).write_pdf(output_pdf)
    print(f"Converted {input_md} -> {output_pdf} with page breaks.")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python3 md_to_pdf.py <input_md> <output_pdf> [lines_per_page]")
        sys.exit(1)
    input_md = sys.argv[1]
    output_pdf = sys.argv[2]
    # Optional third argument for lines_per_page, default to 32 if not provided
    lines_per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 32
    md_to_pdf(input_md, output_pdf)
