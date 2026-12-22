from pathlib import Path

required = [
    'Project Description', 'Objective', 'Technologies Used', 'Requirements',
    'Working Principle', 'Implementation', 'Execution Instructions',
    'Circuit Diagram', 'Results and Output', 'Applications', 'Future Improvements'
]
files = list(Path('projects').rglob('README.md'))
assert files, 'No project README files found'
errors = []
for path in files:
    text = path.read_text(encoding='utf-8')
    missing = [heading for heading in required if f'## {heading}' not in text]
    if missing:
        errors.append(f'{path}: missing {missing}')
assert not errors, '\n'.join(errors)
print(f'Checked {len(files)} project README files')
