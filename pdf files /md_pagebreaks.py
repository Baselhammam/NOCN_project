PAGE_BREAK = '\n\\newpage\n\n'

def get_level(line):
    line = line.lstrip()
    if line.startswith('#'):
        # Header level: #=1, ##=2, etc.
        m = re.match(r'^(#+)', line)
        return len(m.group(1)) if m else 0
    if line == '___':
        return 0
    if line.startswith('-'):
        return 0
    return -1
def get_marker_level(line):
    """
    Assign a numeric level to each marker type for sectioning logic.
    Lower number = higher level.

    Hierarchy (from highest to lowest):
      1. hash_one
      2. hash_two
      3. hash_three
      4. hash_four
      5. double_asterisks_bold (line starts and ends with double asterisks)
      6. hyphen_double_asterisks_bold (line starts with hyphen, space, double asterisks, ends with double asterisks)
      7. hyphen_list or numbered_list (e.g. '1. ')
    """
    stripped = line.strip()
    # Top-level headers
    if stripped.startswith('# '):
        return 1
    elif stripped.startswith('## '):
        return 2
    elif stripped.startswith('### '):
        return 3
    elif stripped.startswith('#### '):
        return 4
    elif stripped.startswith('**') and stripped.endswith('**'):
        return 5
    # - ** marker (hyphen, space, double asterisks, ends with **)
    elif stripped.startswith('- **') and stripped.endswith('**'):
        return 6
    # Indented hyphen list (tab or 2+ spaces then hyphen)
    elif (line.startswith('\t- ') or line.startswith('  - ') or line.startswith('    - ')):
        return 8
    # Top-level hyphen list
    elif line.startswith('- '):
        return 7
    # Indented numbered list (tab or 2+ spaces then digit)
    elif (line.startswith('\t') and len(line.strip()) > 2 and line.strip()[0].isdigit() and line.strip()[1:3] == '. '):
        return 8
    # Top-level numbered list
    elif stripped and stripped[0].isdigit() and stripped[1:3] == '. ':
        return 7
    else:
        return 100  # Not a marker

# Main script logic
import sys
import re

def process_file(input_path, output_path, lines_per_page=40):
    with open(input_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    output_lines = []
    i = 0
    prev_level = -1
    while i < len(lines):
        if lines[i].strip() == '---':
            i += 1
            continue
        curr_level = get_marker_level(lines[i])
        output_lines.append(lines[i])
        # If current line is a boundary, check next marker
        if curr_level >= 0:
            j = i + 1
            # Find next marker
            while j < len(lines) and get_level(lines[j].strip()) == -1:
                output_lines.append(lines[j])
                j += 1
            next_level = get_marker_level(lines[j]) if j < len(lines) else 99
            # Only break if next marker is higher (lower value) than current
            if next_level < curr_level:
                # Instead of replacing, insert ___ as a new line after the section
                output_lines.append('___\n')
            i = j
            prev_level = curr_level
            continue
        i += 1

    # Second pass: insert page breaks only at ___ after lines_per_page
    final_lines = []
    i = 0
    while i < len(output_lines):
        count = 0
        start = i
        # Count up to lines_per_page, with ## headers counting as 3 lines
        while i < len(output_lines) and count < lines_per_page:
            line = output_lines[i]
            final_lines.append(line)
            if line.strip().startswith('## '):
                count += 3  # ## header counts as 3 lines
            else:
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
    if len(sys.argv) < 3:
        print('Usage: python md_pagebreaks.py <input.md> <output.md> [lines_per_page]')
        sys.exit(1)
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    lines_per_page = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    process_file(input_path, output_path, lines_per_page)
