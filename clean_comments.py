import os
import re
IGNORE_DIRS = {'.git', 'node_modules', 'dist', 'assets', 'public', '.expo', 'build', '.next', 'coverage'}
FILE_EXTENSIONS = {
    'js', 'jsx', 'ts', 'tsx',
    'css', 'scss', 'sass', 'less',
    'html', 'htm',
    'vue',
    'py',
    'java',
    'c', 'cpp', 'h', 'hpp',
    'go',
    'rs',
    'rb',
    'php',
    'swift',
    'kt', 'kts',
    'sql',
    'json',
    'xml',
    'yaml', 'yml',
    'sh', 'bash', 'zsh',
    'dockerfile',
    'tf',
}
def remove_general_comments(text, ext):
    """Remove comments based on file type"""
    if ext in {'js', 'jsx', 'ts', 'tsx', 'css', 'scss', 'sass', 'less', 'vue', 'go', 'java', 'c', 'cpp', 'h', 'hpp', 'rs', 'swift', 'kt', 'kts', 'php'}:
        return remove_js_css_comments(text)
    elif ext in {'html', 'htm', 'xml', 'vue'}:
        text = remove_html_comments(text)
        text = remove_js_css_comments(text)
        return text
    elif ext == 'py':
        return remove_python_comments(text)
    elif ext == 'rb':
        return remove_ruby_comments(text)
    elif ext in {'sh', 'bash', 'zsh'}:
        return remove_shell_comments(text)
    elif ext == 'sql':
        return remove_sql_comments(text)
    elif ext == 'json':
        return remove_json_comments(text)
    elif ext in {'yaml', 'yml'}:
        return remove_yaml_comments(text)
    elif ext == 'dockerfile':
        return remove_dockerfile_comments(text)
    else:
        return remove_common_comments(text)
def remove_js_css_comments(text):
    """Remove /* */ and // comments, preserving strings"""
    pattern = re.compile(
        r'("(?:\\.|[^\\"])*"|\'(?:\\.|[^\\\'])*\'|`(?:\\.|[^\\`])*`)' r'|'
        r'(/\*.*?\*/|//[^\r\n]*)',
        re.DOTALL | re.MULTILINE
    )
    def replacer(match):
        if match.group(1):
            return match.group(1)
        return ''
    return pattern.sub(replacer, text)
def remove_html_comments(text):
    """Remove HTML/XML comments <!-- -->"""
    pattern = re.compile(r'<!--.*?-->', re.DOTALL)
    return pattern.sub('', text)
def remove_python_comments(text):
    """Remove Python comments (# ...), preserving strings"""
    pattern = re.compile(
        r'(\'\'\'.*?\'\'\'|""".*?"""|\'(?:\\.|[^\\\'])*\'|"(?:\\.|[^\\"])*")' r'|'
        r'(#[^\r\n]*)',
        re.DOTALL | re.MULTILINE
    )
    def replacer(match):
        if match.group(1):
            return match.group(1)
        return ''
    return pattern.sub(replacer, text)
def remove_ruby_comments(text):
    """Remove Ruby comments (# ...), preserving strings"""
    pattern = re.compile(
        r'(\'(?:\\.|[^\\\'])*\'|"(?:\\.|[^\\"])*"|`(?:\\.|[^\\`])*`|%q\{.*?\}|%Q\{.*?\})' r'|'
        r'(#[^\r\n]*)',
        re.DOTALL | re.MULTILINE
    )
    def replacer(match):
        if match.group(1):
            return match.group(1)
        return ''
    return pattern.sub(replacer, text)
def remove_shell_comments(text):
    """Remove shell comments (# ...), preserving strings"""
    lines = text.split('\n')
    cleaned_lines = []
    for line in lines:
        in_string = False
        string_char = None
        for i, char in enumerate(line):
            if char in ('"', "'") and (i == 0 or line[i-1] != '\\'):
                if not in_string:
                    in_string = True
                    string_char = char
                elif char == string_char:
                    in_string = False
            elif char == '#' and not in_string:
                line = line[:i]
                break
        if line.strip():
            cleaned_lines.append(line.rstrip())
    return '\n'.join(cleaned_lines)
def remove_sql_comments(text):
    """Remove SQL comments (-- and /* */), preserving strings"""
    pattern = re.compile(
        r'(\'(?:\'\'|[^\'])*\'|"(?:""|[^"])*")' r'|'
        r'(/\*.*?\*/|--[^\r\n]*)',
        re.DOTALL | re.MULTILINE
    )
    def replacer(match):
        if match.group(1):
            return match.group(1)
        return ''
    return pattern.sub(replacer, text)
def remove_json_comments(text):
    """Remove JSON-specific comments (// and /* */)"""
    pattern = re.compile(
        r'(\"(?:\\.|[^\\"])*\")' r'|'
        r'(//[^\r\n]*|/\*.*?\*/)',
        re.DOTALL | re.MULTILINE
    )
    def replacer(match):
        if match.group(1):
            return match.group(1)
        return ''
    return pattern.sub(replacer, text)
def remove_yaml_comments(text):
    """Remove YAML comments (# ...), preserving strings"""
    pattern = re.compile(
        r'(\'(?:\\.|[^\\\'])*\'|"(?:\\.|[^\\"])*"|`(?:\\.|[^\\`])*`|>[ ]?[\r\n].*?(?:\r?\n\r?\n|$))' r'|'
        r'(#[^\r\n]*)',
        re.DOTALL | re.MULTILINE
    )
    def replacer(match):
        if match.group(1):
            return match.group(1)
        return ''
    return pattern.sub(replacer, text)
def remove_dockerfile_comments(text):
    """Remove Dockerfile comments (# ...)"""
    lines = text.split('\n')
    cleaned_lines = []
    for line in lines:
        stripped = line.lstrip()
        if not stripped.startswith('#'):
            cleaned_lines.append(line)
        else:
            pass
    return '\n'.join(cleaned_lines)
def remove_common_comments(text):
    """Attempt to remove common comment patterns as a fallback"""
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)
    text = re.sub(r'//[^\r\n]*', '', text)
    text = re.sub(r'#[^\r\n]*', '', text)
    text = re.sub(r'<!--.*?-->', '', text, flags=re.DOTALL)
    return text
def clean_project(directory):
    """Main function to clean comments from all files in the project"""
    cleaned_count = 0
    skipped_files = []
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for file in files:
            filepath = os.path.join(root, file)
            ext = os.path.splitext(file)[1].lower().lstrip('.')
            if file.lower() == 'dockerfile':
                ext = 'dockerfile'
            elif '.' not in file and ext == '':
                continue
            if ext not in FILE_EXTENSIONS:
                continue
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                new_content = remove_general_comments(content, ext)
                if new_content != content:
                    new_content = os.linesep.join([s.rstrip() for s in new_content.splitlines() if s.strip()])
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"✅ Cleaned: {filepath}")
                    cleaned_count += 1
            except Exception as e:
                print(f"⚠️ Skipped {filepath}: {e}")
                skipped_files.append(filepath)
    print(f"\n🎉 Done! Successfully removed comments from {cleaned_count} files.")
    if skipped_files:
        print(f"⚠️ Skipped {len(skipped_files)} files due to errors.")
if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    print("Starting comprehensive comment cleanup...")
    print(f"Will clean these file types: {', '.join(sorted(FILE_EXTENSIONS))}\n")
    clean_project(current_dir)