import os
import argparse
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITERS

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
    function_results_list = []

    # loop to make it an agent that saves its own chat history and tool calls and iterates until done or a limit
    i = 0
    for _ in range(MAX_ITERS):
        
        response, function_results_list = generate_content(client, messages, args, function_results_list)

        """ if response == "done":
            print("No more function calls")
            break """
        
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        messages.append(types.Content(role="user", parts=function_results_list))
        # print(f"messages: {messages}")
        """ if messages[-2] == messages[-1]:
            print("Repeated function call, loop broken")
            sys.exit(1) """

        i += 1
        if i >= MAX_ITERS:
            print(response.text)
            print("Done")
            break

    #official answer
    """ for _ in range(MAX_ITERS):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")

    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1) """


def generate_content(client, messages, args, function_results_list):
    # get response from model
    # my format for contents: contents=f"{args.user_prompt}" ; below is how boot.dev did it.
    # within config args: temperature=0 to impose determinism
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], 
            system_instruction=system_prompt,
            temperature=0.5),
    )
    
    # get token usage metadata out of the GenerateContentResponse object in the "response" variable
    usage_info = response.usage_metadata
    if usage_info == None: # if not response.usage_metadata:
        raise RuntimeError("Failed API request for metadata.")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {usage_info.prompt_token_count}")
        print(f"Response tokens: {usage_info.candidates_token_count}")

    # official answer
    """ if response.candidates:
        for candidate in response.candidates:
            if candidate.content:
                messages.append(candidate.content)

    if not response.function_calls:
        return response.text """

    # print(f"response.function_calls: {response.function_calls}")
    # [FunctionCall(id=None, args={'file_path': 'tests.py'}, name='run_python_file')]
    # function_call = (response.function_calls.name, response.function_calls.args)
 
    if response.function_calls:
        for func_call in response.function_calls:
            print(f"Calling function: {func_call.name}({func_call.args})")
        function_call_result = call_function(response.function_calls)
    else:
        print("Response:")
        print(response.text)
        sys.exit()
        # raise Exception("No function calls were produced")

    if function_call_result.parts == []:
        raise Exception("Function call did not return parts")

    if function_call_result.parts[0].function_response == None:
        raise Exception("Function call did not return function_response")

    if function_call_result.parts[0].function_response.response == None:
        raise Exception("Function call did not return function_response.response")
    
    function_results_list.append(function_call_result.parts[0])

    return response, function_results_list

    # official answer
    # messages.append(types.Content(role="user", parts=function_responses))


    """ print(function_results_list)

    if args.verbose:
        print(f"-> {function_call_result.parts[0].function_response.response}") """



if __name__ == "__main__":
    main()
