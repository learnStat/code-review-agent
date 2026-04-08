import os
from dotenv import load_dotenv

load_dotenv()
# Limit file access to a specific base directory for security
BASE_DIRECTORY = os.path.realpath(
    os.getenv("ALLOWED_BASE_DIR", os.getcwd())
)
# Ensure the base directory exists
if not os.path.isdir(BASE_DIRECTORY):
      raise ValueError(f"ALLOWED_BASE_DIR '{BASE_DIRECTORY}' is not a valid directory.")

# Limit file types to read for security and relevance
ALLOWED_EXTENSIONS = [".py", ".js", ".java"]
def _valid_target_path(target_path: str) -> bool:
    """
    Checks if the target path is valid and within the allowed base directory.
    It should return True if the path is valid, and False otherwise.
    """
    real_path = os.path.realpath(os.path.abspath(target_path))
    return real_path.startswith(BASE_DIRECTORY + os.sep) and os.path.exists(real_path)


def read_target(target_path: str) -> dict:
    """
    takes the full path to the file or directory and returns the name of the file (key) and its content (value).
    When the path is not found - it returns File Not Found error 
    When it does not find the code files - it returns no code files found error.
    """
    
    if not _valid_target_path(target_path):
        raise ValueError(f"Access denied: path '{target_path}' is outside the allowed directory")

    if os.path.isfile(target_path):
        return {target_path: _read_file(target_path)}
    elif os.path.isdir(target_path):
        return _read_directory(target_path)
    else:
        raise FileNotFoundError(f"Path '{target_path}' not found.")

def _read_file(file_path: str) -> str:
    """
    takes in the path to a file and returns its content as a string. It should only read files with allowed extensions.
    If the file extension is not allowed, it should raise an error."""

    _, ext = os.path.splitext(file_path)
    if ext in ALLOWED_EXTENSIONS:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
            return file.read()
    else:
        raise ValueError(f"File extension '{ext}' is not allowed.")

def _read_directory(directory_path: str) -> dict:
    """
    takes in the path to a directory and returns a dictionary of all code files (key: filename, value: content).
    it will invoke the _read_file function for each file in the directory. If no code files are found, it should raise an error.    
    """
    code_files = {}
    for root,_, files in os.walk(directory_path):
        for file in files:
            if file.startswith('.') or file.startswith('__'):
                continue  # Skip hidden and special files
            file_path = os.path.join(root, file)
            try:
                content = _read_file(file_path)
                code_files[file_path] = content
            except ValueError:
                print(f"[File Reader] Skipping file '{file_path}' due to disallowed extension.")
                continue  # Skip files with disallowed extensions
    if not code_files:
        raise ValueError("No code files found in the directory.")
    return code_files

