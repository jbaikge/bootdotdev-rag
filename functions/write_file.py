import os
import os.path

from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the provided contents to a specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        propertyOrdering=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        abs_working = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(abs_working, file_path))

        common_path = os.path.commonpath([abs_working, target_path])
        if common_path != abs_working:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_path):
            return f'Error: cannot write to {file_path} as it is a directory'

        target_dir = os.path.dirname(target_path)
        os.makedirs(target_dir, exist_ok=True)

        with open(target_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
