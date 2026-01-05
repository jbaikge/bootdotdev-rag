import os.path

from google.genai import types

from config import MAX_CHARS


schema_get_file_contents = types.FunctionDeclaration(
    name="get_file_contents",
    description="Retrieves the content of a specified file relative to the working directory, providing up to %d bytes" % MAX_CHARS,
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get content from, relative to the working directory",
            ),
        },
    ),
)


def get_file_contents(working_directory, file_path):
    try:
        abs_working = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(abs_working, file_path))

        common_path = os.path.commonpath([abs_working, target_path])
        if common_path != abs_working:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_path, "r") as f:
            content = f.read(MAX_CHARS)

            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content
    except Exception as e:
        return f"Error: {e}"
