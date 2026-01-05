import os.path
import subprocess

from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a specified python file within the working directory and returns the resulting STDOUT and STDERR",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        propertyOrdering=["file_path", "args"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Arguments to supply when executing the python file",
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(abs_working, file_path))

        common_path = os.path.commonpath([abs_working, target_path])
        if common_path != abs_working:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_path]

        if args is not None:
            command.extend(args)

        process = subprocess.run(
            command,
            text=True,
            timeout=30,
            capture_output=True,
        )

        output = []
        if process.returncode > 0:
            output.append(f"Process exited with code {process.returncode}")

        if process.stdout == "" and process.stderr == "":
            output.append("No output produced")

        if process.stdout != "":
            output.append(f"STDOUT: {process.stdout}")

        if process.stderr != "":
            output.append(f"STDERR: {process.stderr}")

        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"
