import os
from config import MAX_CHARS
from google.genai import types


def get_file_content(working_dir, file_path):
    try:
        working_dir_abspath = os.path.abspath(working_dir)
        target_file = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        valid_target_file = (
            os.path.commonpath([working_dir_abspath, target_file])
            == working_dir_abspath
        )

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r", encoding="utf-8") as file:
            data = file.read(MAX_CHARS)
            if file.read(1):
                data += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return data

    except Exception as e:
        return f"Error: cannot list content of file {file_path}: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Safely reads a file within a restricted directory, enforcing a character limit to 10000. Returns the contents of the file in text format or error.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_dir": types.Schema(
                type=types.Type.STRING,
                description="The restricted area(directory) to read files within.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path name for example something.txt",
            ),
        },
    ),
)
