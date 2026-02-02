import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():

    # content arguments
    parser = argparse.ArgumentParser(description="PyChat")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt` and `args.verbose`

    # get API key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("Gemini API key not set.")

    # use API key to create new instance of Gemini client
    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    generate_content(client, messages, args)


def generate_content(client, messages, args):
    # get response from model
    # my format for contents: contents=f"{args.user_prompt}" ; above is how boot.dev did it.
    # within config args: temperature=0 to impose determinism
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], 
            system_instruction=system_prompt,
            temperature=0.5),
    )
    
    # print(f"response.function_calls: {response.function_calls}")
    # [FunctionCall(id=None, args={'file_path': 'tests.py'}, name='run_python_file')]
    # function_call = (response.function_calls.name, response.function_calls.args)

    function_call_result = call_function(response.function_calls)

    if function_call_result.parts == []:
        raise Exception("Function call did not return parts")

    if function_call_result.parts[0].function_response == None:
        raise Exception("Function call did not return function_response")

    if function_call_result.parts[0].function_response.response == None:
        raise Exception("Function call did not return response")
    
    function_results_list = []
    function_results_list.append(function_call_result.parts[0])

    if args.verbose:
        print(f"-> {function_call_result.parts[0].function_response.response}")

    # get token usage metadata out of the GenerateContentResponse object in the "response" variable
    """ usage_info = response.usage_metadata
    if usage_info == None: # if not response.usage_metadata:
        raise RuntimeError("Failed API request for metadata.")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {usage_info.prompt_token_count}")
        print(f"Response tokens: {usage_info.candidates_token_count}")

    if response.function_calls != None:
        for func_call in response.function_calls:
            print(f"Calling function: {func_call.name}({func_call.args})")
    else:
        print("Response:")
        print(response.text) """

if __name__ == "__main__":
    main()
