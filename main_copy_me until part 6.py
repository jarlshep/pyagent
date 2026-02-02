import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():

    # content arguments
    parser = argparse.ArgumentParser(description="PyChat")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    # get API key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("Gemini API key not set.")

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # use API key to create new instance of Gemini client
    client = genai.Client(api_key=api_key)
    # get response from model
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
    )
    # my format for contents: contents=f"{args.user_prompt}" ; above is how boot.dev did it.

    # get token usage metadata out of the GenerateContentResponse object in the "response" variable
    usage_info = response.usage_metadata
    if usage_info == None: # if not response.usage_metadata:
        raise RuntimeError("Failed API request for metadata.")

    print(f"Prompt tokens: {usage_info.prompt_token_count}")
    print(f"Response tokens: {usage_info.candidates_token_count}")
    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()
