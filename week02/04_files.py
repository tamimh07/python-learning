# Week 2, Part D1: writing and reading text files
from pathlib import Path

folder = Path(__file__).parent
note_file = folder / 'notes.txt'

#1. Write ('w' replaces any old content)
with open(note_file, 'w', encoding='utf-8') as f:
    f.write('Site A: pH 7.2\n')
    f.write('Site B: pH 6.4\n')
print('File written')

#2. Read everything at once
with open(note_file, 'r', encoding='utf-8') as f: 
    content = f.read()
print(content)

#3. Read line by line
with open(note_file, 'r', encoding='utf-8') as f: 
    for line in f: 
        print(line.strip())

#4. Append a line
with open(note_file, 'a', encoding='utf-8') as f:
    f.write('Site C: pH 8.9\n')

#5. Count lines
with open(note_file, 'r', encoding='utf-8') as f: 
    lines = f.readlines()
print(len(lines), 'lines')

