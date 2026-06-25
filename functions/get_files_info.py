from google.genai import types
import os


# Gemini function declaration
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    except OSError as e:
        return f'Error: OS Error {e}'

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{target_dir}" is not a directory'
    else:
        # return f'Success: "{directory}" is within the working directory'
        pass

    # continue
    dir_contents = ""
    dir_list = os.listdir(target_dir)
    for name in dir_list:
        try:
            size = os.path.getsize(target_dir + '/' + name)
            is_dir = os.path.isdir(target_dir + '/' + name)
        except OSError as e:
            return f'Error: OS Error {e}'

        dir_contents = dir_contents + f"- {name}: file_size={size}, is_dir={is_dir}\n"

    return dir_contents
