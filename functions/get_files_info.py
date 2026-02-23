import os
from google.genai import types


def get_files_info(working_dir, directory="."):
    try:
        working_dir_abspath = os.path.abspath(working_dir)
        target_dir = os.path.normpath(os.path.join(working_dir_abspath, directory))
        valid_target_dir = (
            os.path.commonpath([working_dir_abspath, target_dir]) == working_dir_abspath
        )

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        dir_label = "current" if directory == "." else f"'{directory}'"
        result = f"Result for {dir_label} directory\n"
        for filename in os.listdir(target_dir):
            file_path = os.path.join(target_dir, filename)
            is_dir = os.path.isdir(file_path)
            size = os.path.getsize(file_path)
            result += f"- {filename}: file_size={size} bytes, is_dir={is_dir}\n"
        return result
    except Exception as e:
        return f"Error: cannot list file metadata: {e}"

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
