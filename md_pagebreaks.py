PAGE_BREAK = '\n\\newpage\n\n'

def get_priority(line):
    line = line.lstrip()
    if line.startswith('# '):
        return 1
    elif line.startswith('## '):
        return 2
    elif line.startswith('### '):
        return 3
    elif line.startswith('#### '):
        return 4
    elif re.match(r'\d+\. ', line):
        return 6
    elif line.startswith('**'):
        return 5
    elif line.startswith('-'):
        return 6
    else:
        return 99  # lowest priority for normal text

import re



def insert_page_breaks(input_path, output_path, lines_per_page=16):
    with open(input_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    output_lines = []
    # First pass: build output with ___ section breaks only
    for i in range(len(lines)):
        if lines[i].strip() == '---':
            continue
        output_lines.append(lines[i])
        if i < len(lines) - 1:
            curr_priority = get_priority(lines[i])
            next_priority = get_priority(lines[i+1])
            if curr_priority > next_priority:
                output_lines.append('___\n')

    # Second pass: insert page breaks only at ___ after lines_per_page
    final_lines = []
    i = 0
    while i < len(output_lines):
        count = 0
        start = i
        # Count up to lines_per_page
        while i < len(output_lines) and count < lines_per_page:
            final_lines.append(output_lines[i])
            count += 1
            i += 1
        # After lines_per_page, look for the next ___
        found_break = False
        for j in range(i, len(output_lines)):
            if output_lines[j].strip() == '___':
                final_lines.append(PAGE_BREAK)
                # Only insert one page break per chunk
                i = j + 1
                found_break = True
                break
        if not found_break and i < len(output_lines):
            # If no ___ found, just continue
            pass

    with open(output_path, 'w', encoding='utf-8') as f:
        f.writelines(final_lines)

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 3:
        print('Usage: python md_pagebreaks.py <input.md> <output.md> [lines_per_page]')
        sys.exit(1)
    input_md = sys.argv[1]
    output_md = sys.argv[2]
    lines_per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    insert_page_breaks(input_md, output_md, lines_per_page)
    print(f'Processed {input_md} -> {output_md} with page breaks.')
