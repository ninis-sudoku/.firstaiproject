
'''
Features to be added:
- loading notes (read)
- Delete notes (when hover, it underlines)
- if features get too much, we move the notes into another page
- 

'''

import json
from tkinter import filedialog
from pathlib import Path

# Read notes.json file and retrieve the whole content
def get_all_notes():
    with open('data/notes.json','r') as f:
        content = json.load(f)
        return content

# Overwrite notes.json (dumping modified notes)
def dump_notes(notes):
    with open('data/notes.json', 'w') as f:
        json.dump(notes, f, indent=4)

# Function for user to browse files
def file_browse():
    file_name = filedialog.askopenfilename(initialdir='/',
                                           title='Select a file',
                                           filetypes= (('Text files', '*.txt'),
                                                        ('all files', '*.*')))
    return file_name

# Function to obtain all file names
def get_file_names():
    file_names = []
    content = get_all_notes()
    for note in content:
        file_name = Path(note['file']).stem
        file_names.append(file_name)
    return file_names

# Function to get a specific file's content
def get_file_content(file_name):
    if file_name:
        content = get_all_notes()
        for note in content:
            if file_name == Path(note['file']).stem:
                return note['content']
    else:
        return ''

# Functioning feature for the add notes button
def add_notes():
    file_name = file_browse()
    if not file_name:
        return # User cancelled --> No files
    
    # Read the content of the selected file
    with open(file_name, 'r') as f:
        content = f.read()

    # Load existing notes.json (Creates a new list if empty)
    try:
        notes = get_all_notes()
        # Check if file name already exists
        for note_section in notes:

            if file_name == note_section['file']:

                return {
                    "status": "duplicate",
                    "file_name": file_name,
                    "content": content
                }
            
    except (FileNotFoundError, json.JSONDecodeError):
        notes = []

    # Appends new notes as a structured object
    notes.append({
        'file' : file_name,
        'content' : content
    })

     # Save back to notes.json
    dump_notes(notes)
    
    return {
        "status": "saved"
    }

# Rewrite notes
def rewrite_notes(file_name, content):
    notes = get_all_notes()

    for note in notes:

        if Path(note['file']).stem == file_name:
            note['content'] = content
            break

    dump_notes(notes)

# Delete notes
def delete_file(file_name):
    notes = get_all_notes()
    for i in range(len(notes)):
        file = notes[i]['file']
        if file_name == Path(file).stem:
            delete_index = i
            del notes[delete_index]
    dump_notes(notes)