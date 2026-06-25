from config import MAX_CHARS # MAX_CHARS from config.py in base dir
from google.genai import types
import os

# Gemini function declaration
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of the named file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Name of the file to read including its path relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    except OSError as e:
        return f'Error: OS Error {e}'

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: file not found or is not a regular file: "{file_path}"'
    else:
        # return f'Success: "{directory}" is within the working directory'
        pass

    # alright let's open it and read
    try:
        f = open(target_file, 'r')
        content = f.read(MAX_CHARS)

        # After reading the first MAX_CHARS...
        if f.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except ValueError as e:
        return f'Error: ValueError {e}'

    return content 
