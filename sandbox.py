import os

WORKSPACE_DIR = os.path.abspath("workspace")

def get_safe_path(filename):
    os.makedirs(WORKSPACE_DIR, exist_ok=True)
    target_path = os.path.abspath(os.path.join(WORKSPACE_DIR, filename))
    
    if not target_path.startswith(WORKSPACE_DIR + os.sep):
        raise PermissionError("Access denied: Path escapes the workspace sandbox.")
        
    return target_path
