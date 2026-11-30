import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        absolute_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = (
            os.path.commonpath([working_dir_abs, absolute_file_path]) == working_dir_abs
        )

        if valid_target_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(absolute_file_path) is not True:
            return f'Error: "{file_path}" does not exist or is not a regular file'

        extension = os.path.splitext(absolute_file_path)[1]

        if extension != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", absolute_file_path]

        if args:
            command.extend(args)

        command_result = subprocess.run(
            command, capture_output=True, cwd=working_dir_abs, text=True, timeout=30
        )

        result = ""
        if command_result.returncode != 0:
            result += f"Process exited with code {command_result.returncode}"

        if not command_result.stdout and not command_result.stderr:
            result += "\nNo output produced"
        else:
            result += (
                f"\nSTDOUT:{command_result.stdout}\nSTDERR:{command_result.stderr}"
            )

        return result
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a target python file and returns the return code, stdout, and stderr.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path indicating file to be run.",
                },
                "args": {
                    "type": "array",
                    "description": "Array of 'item' strings that are parsed as arguments.",
                },
            },
        },
    },
}
