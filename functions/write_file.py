import os
import os.path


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
