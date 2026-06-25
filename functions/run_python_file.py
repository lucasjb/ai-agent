import os
import subprocess

from google.genai import types


# Gemini function declaration
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Attempts to run the named file as a Python program with arguments provided and returns a string representing the program's output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of arguments to be provided to the program",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="A single argument",
                ),
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory: str, file_path: str, args: list[str]
                    | None = None) -> str:
    try:
        wdir_abs = os.path.abspath(working_directory)
        tfile = os.path.normpath(os.path.join(wdir_abs, file_path))
    except OSError as e:
        return f'Error: OS Error: {e}'

    # Now we have our absolute working directory and our absolute file path.
    # Their commonpath should match the working directory
    is_valid_tpath = os.path.commonpath([wdir_abs, tfile]) == wdir_abs

    if not is_valid_tpath:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(tfile):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not tfile.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'

    # All our checks passed let's get ready
    command = ["python", tfile]

    # If we have arguments, appened them
    if args:
        command.extend(args)

    # Execute the command
    try:
        cp = subprocess.run(command, capture_output=True, cwd=wdir_abs,
                               timeout=30, text=True)
    except OSError as e:
        return f'Error: OS Error: {e}'

    # Construct our result string
    result = ''
    if cp.returncode != 0:
        result = f'Process exited with code {cp.returncode}\n'

    if cp.stdout == '' and cp.stderr == '':
        result += 'No output produced\n'
    else:
        if len(cp.stdout) > 0:
            result += f'STDOUT: {cp.stdout}\n'
        if len(cp.stderr) > 0:
            result += f'STDERR: {cp.stderr}\n'

    return result
