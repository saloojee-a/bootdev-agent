import os

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = (
            os.path.commonpath([working_dir_abs, file_path]) == working_dir_abs
        )

        if valid_target_dir == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(file_path) is not True:
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(file_path, "r") as f:
            file_contents = f.read(MAX_CHARS)
            if f.read(1):
                file_contents += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        result = file_contents
        return result
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Gets file content of a specific target file. Returns the contents as a string.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path from which to extract contents from.",
                },
            },
        },
    },
}
