# write_file.py
import os
from google.genai import types


# Gemini function declaration
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Takes a string of text 'content' and writes it to the named file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text that should be written to file",
            ),
        },
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = (
                os.path.normpath(os.path.join(working_dir_abs, file_path)))
    except OSError as e:
        return f'Error: OS Error {e}'

    # os.path.commonpath takes a list of paths and returns the common part, e.g
    # [ /usr/local/bin, /usr/local ] returns /usr/local, in this case the
    # common path of absolute working directory and the target file should be
    # the same as the absolute working directory, that is the user isn't trying
    # to "break out" of the current directory
    valid_target_dir = (os.path.commonpath([working_dir_abs, target_file])
                        == working_dir_abs)

    if not valid_target_dir:
        return f'Error: Cannot write to {file_path} as it is outside the permitted working directory'

    if os.path.isdir(file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    # Create all the directories up to file_path If argument file is in the
    # cwd, dirname() returns '' and makedirs() won't handle this nicely
    if(os.path.dirname(file_path)):
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

    # Open the file for writing
    try:
        with open(file_path, "w") as f:
            f.write(content)
    except OSError as e:
        return f'Error: OS Error {e}'

    return f'Successfully wrote to "{file_path} ({len(content)} characters written)'
