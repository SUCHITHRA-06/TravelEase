
def check_braces(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    braces = []
    template_tags = []
    
    lines = content.split('\n')
    for i, line in enumerate(lines):
        line_num = i + 1
        pos = 0
        while pos < len(line):
            if line[pos:pos+2] == '{{':
                template_tags.append(('{{', line_num))
                pos += 2
            elif line[pos:pos+2] == '}}':
                if not template_tags or template_tags[-1][0] != '{{':
                    print(f"Error: unmatched }} at line {line_num}")
                else:
                    template_tags.pop()
                pos += 2
            elif line[pos:pos+2] == '{%':
                template_tags.append(('{%', line_num))
                pos += 2
            elif line[pos:pos+2] == '%}':
                if not template_tags or template_tags[-1][0] != '{%':
                    print(f"Error: unmatched %}} at line {line_num}")
                else:
                    template_tags.pop()
                pos += 2
            elif line[pos] == '{':
                braces.append(('{', line_num))
                pos += 1
            elif line[pos] == '}':
                if not braces or braces[-1][0] != '{':
                    print(f"Error: unmatched }} at line {line_num}")
                else:
                    braces.pop()
                pos += 1
            else:
                pos += 1
    
    for tag_type, line_num in template_tags:
        print(f"Error: unclosed {tag_type} starting at line {line_num}")
    for brace_type, line_num in braces:
        print(f"Error: unclosed {brace_type} starting at line {line_num}")
    
    # Check for spaced template tags { { or } }
    import re
    spaced_tags = re.findall(r'\{ \{|\} \}', content)
    if spaced_tags:
        print(f"Error: found spaced template tags in {filename}: {spaced_tags}")

files_to_check = [
    r'c:\Users\sajit\Desktop\project\backend\templates\admin_dashboard.html',
    r'c:\Users\sajit\Desktop\project\backend\templates\destinations.html'
]

for f in files_to_check:
    print(f"Checking {f}...")
    check_braces(f)
