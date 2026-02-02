import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Takes a specified Python file in the working directory with the included CLI arguments and runs the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to Python file that is to be run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Array of additional CLI arguments for running the Python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="CLI argument for running the Python file",
                )
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not abs_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python3", abs_file_path] # or python or ["timeout 30s python3", abs_file_path]
        if args:
            command.extend(args)

        completed_process_obj = subprocess.run(command, stdout=True, stderr=True, timeout=30, text=True)

        if completed_process_obj.stderr == "" and completed_process_obj.stdout == "":
            return "No output produced"
        
        if completed_process_obj.returncode != 0:
            return f"Process exited with code {completed_process_obj.returncode}"

        return f"STDOUT: {completed_process_obj.stdout}\nSTDERR: {completed_process_obj.stderr}"
    except subprocess.TimeoutExpired:
        print("Command timed out")
    except Exception as e:
        return f"Error: executing Python file: {e}"








