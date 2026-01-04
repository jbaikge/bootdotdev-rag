import os
import os.path

from google.genai import types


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


def get_files_info(working_directory, directory="."):
    abs_working = os.path.abspath(working_directory)

    target_dir = os.path.normpath(os.path.join(abs_working, directory))
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    common_path = os.path.commonpath([abs_working, target_dir])
    is_valid = common_path == abs_working
    if not is_valid:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    """
    - README.md: file_size=1032 bytes, is_dir=False
    - src: file_size=128 bytes, is_dir=True
    - package.json: file_size=1234 bytes, is_dir=False
    """

    items = []
    try:
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            isdir = os.path.isdir(filepath)
            size = os.path.getsize(filepath)
            items.append(f"- {filename}: file_size={size}, is_dir={isdir}")
    except Exception as e:
        return f"Error: {e}"

    return "\n".join(items)
