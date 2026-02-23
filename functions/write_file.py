import os
from google.genai import types


def write_file(working_dir, file_path, content):
    try:
        working_dir_abspath = os.path.abspath(working_dir)
        target_file = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        valid_target_file = (
            os.path.commonpath([working_dir_abspath, target_file])
            == working_dir_abspath
        )

        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(name=os.path.dirname(target_file), exist_ok=True)

        with open(target_file, "w") as file:
            file.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception as e:
        return f'Error: cannot write to file "{file_path}": {e}'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Safely writes content to a file within a restricted directory, automatically creating missing subfolders while blocking path traversal and directory overwrites.",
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
