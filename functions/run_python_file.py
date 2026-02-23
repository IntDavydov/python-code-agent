import os
import subprocess
from google.genai import types


def run_python_file(working_dir, file_path, args=None):
    try:
        working_dir_abspath = os.path.abspath(working_dir)
        target_file = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        valid_target_file = (
            os.path.commonpath([working_dir_abspath, target_file])
            == working_dir_abspath
        )

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)

        completed_process = subprocess.run(
            command, cwd=working_dir_abspath, capture_output=True, text=True, timeout=30
        )

        res = ""
        if completed_process.returncode != 0:
            res += f"Process exited with code {completed_process.returncode}."
        if not completed_process.stdout and not completed_process.stderr:
            res += "No output produced"
        if completed_process.stdout:
            res += f"STDOUT:\n{completed_process.stdout}"
        if completed_process.stderr:
            res += f"STDERR:\n{completed_process.stderr}"

        return res
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Safely executes a Python script within a restricted directory, capturing its output and handling errors while enforcing path sandboxing and execution timeouts.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_dir": types.Schema(
                type=types.Type.STRING,
                description="The restricted area(directory) to overwrite/write files within.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path name for example something.txt to overwrite/write data to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="This text will be written to a file overwrites its contents or creating new file with this content",
            ),
        },
    ),
)
