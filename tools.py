from datetime import datetime
from sandbox import get_safe_path

def get_current_time():
    return str(datetime.now())

def save_note(note):
    with open("notes.txt", "a", encoding="utf-8") as f:
        f.write(note + "\n")
    return f"Saved note: {note}"

def write_file(filename, content):
    try:
        safe_path = get_safe_path(filename)
        with open(safe_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote to {filename} in workspace."
    except Exception as e:
        return f"Error writing file: {e}"

def read_file(filename):
    try:
        safe_path = get_safe_path(filename)
        with open(safe_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Returns the current date and time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "save_note",
            "description": "Saves a personal note or reminder to a local text file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "note": {
                        "type": "string",
                        "description": "The exact text of the note to save."
                    }
                },
                "required": ["note"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Creates or overwrites a file inside the safe workspace folder.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "The name of the file (e.g., 'menu.txt' or 'plan.md')."
                    },
                    "content": {
                        "type": "string",
                        "description": "The text content to write into the file."
                    }
                },
                "required": ["filename", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Reads the contents of a file inside the safe workspace folder.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "The name of the file to read from the workspace."
                    }
                },
                "required": ["filename"]
            }
        }
    }
]

