import os
from google.genai import types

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

# official boot.dev answer below

def get_files_info(working_directory, directory="."):

    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        # this var is a Boolean True or False depending on the comparison, never seen this before
        valid_target_dir = os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir

        if directory == ".":
            print(f"Result for current directory:")
        else:
            print(f"Result for {directory} directory:")
        
        if os.path.isdir(target_dir) == False:
            print(f"directory is {directory}")
            raise TypeError

        if valid_target_dir == False:
            raise ValueError

        dir_listing = os.listdir(target_dir)
        for item in dir_listing:
            path = os.path.join(target_dir, item)
            if os.path.isfile(path) == True:
                print(f"    - {item}: file_size={os.path.getsize(path)}, is_dir=False")
            if os.path.isdir(path) == True:
                print(f"    - {item}: is_dir=True")

    except ValueError: 
        print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    except TypeError:
        print(f'Error: "{directory}" is not a directory')
    except:
        print("Error: Error in try block")

# official answer
""" def get_files_info(working_directory, directory="."):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        files_info = []
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}" """