import os
from config import MAX_CHARS 

def get_file_content(working_dir, file_path):
    try:
        working_dir_abspath = os.path.abspath(working_dir)
        target_file = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        valid_target_file = os.path.commonpath([working_dir_abspath, target_file]) == working_dir_abspath

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r", encoding="utf-8") as file:
            data = file.read(MAX_CHARS)
            if file.read(1):
                data += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return data

    except:
        return "Error: cannot list file content"
