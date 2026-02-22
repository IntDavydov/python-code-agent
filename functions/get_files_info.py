import os

def get_files_info(working_dir, directory="."):
    try:
        working_dir_abspath = os.path.abspath(working_dir)
        target_dir = os.path.normpath(os.path.join(working_dir_abspath, directory))
        valid_target_dir = os.path.commonpath([working_dir_abspath, target_dir]) == working_dir_abspath

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        dir_label = "current" if directory == "." else f"'{directory}'"
        print(f"Result for {dir_label} directory")
        for filename in os.listdir(target_dir):
            filePath = os.path.join(target_dir, filename)
            is_dir = os.path.isdir(filePath)
            size = os.path.getsize(filePath)

            print(f"- {filename}: file_size={size} bytes, is_dir={is_dir}")
    except:
        return f"Error: cannot list file metadata"


