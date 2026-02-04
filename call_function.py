from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.write_file import schema_write_file, write_file
from functions.run_python_file import schema_run_python_file, run_python_file
from config import WORKING_DIR

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_write_file, schema_run_python_file],
)

function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}

def call_function(function_call, verbose=False):

    # function_call is a list of one item which is an object in this form [FunctionCall(id=None, args={'file_path': 'tests.py'}, name='run_python_file')]

    if verbose:
        print(f"Calling function: {function_call[0].name}({function_call[0].args})")
    else:
        print(f" - Calling function: {function_call[0].name}")

    if function_call[0].name == None:
        function_name = ""
    else:
        function_name = function_call[0].name

    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    args = dict(function_call[0].args) if function_call[0].args else {}
    args["working_directory"] = WORKING_DIR

    function_result = function_map[function_name](**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )