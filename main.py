import os
import argparse

from dotenv import load_dotenv
from google import genai

from functions.prompts import system_prompt
from functions.call_function import available_functions, call_function

from google.genai import types


load_dotenv()

parser = argparse.ArgumentParser(description="ChatBot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages: list[types.Content] = [
    types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
]

api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("required GEMINI_API_KEY env var not found")

client = genai.Client(api_key=api_key)

# Main function
def main():
    # Make it a looper
    for _ in range(20):
        response = client.models.generate_content(
                model="gemini-2.5-flash", contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions],
                                                   system_instruction=system_prompt)
                )

        if (response.usage_metadata == None):
            raise RuntimeError("failed API request")

        if (args.verbose):
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        # types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
        # messages: list[types.Content] = [
        # ]
        # Add prior context
        if (response.candidates):
            for rc in response.candidates:
                messages.append(rc.content)

        function_results_list = []
        if (response.function_calls): # Handle one or more function calls
            for fc in response.function_calls:
                # print(f"Calling function: {fc.name}({fc.args})")
                function_call_result = call_function(fc)
                if (function_call_result.parts == []): # returns an empty list
                    raise Exception(f"Function call result parts empty!")
                elif (function_call_result.parts[0].function_response == None):
                    raise Exception(f"Parts index zero is None!")
                elif (function_call_result.parts[0].function_response.response == None):
                    raise Exception(f"Function result is None!")
                else:
                    function_results_list.append(function_call_result.parts[0])
                    if (args.verbose):
                        print(f"-> {function_call_result.parts[0].function_response.response}")
        else: # Handle a simple text response
            print(f"Response: {response.text}")
            # There are no more function calls to process, this is the end
            return

        # Add function call result to messages
        messages.append(types.Content(role="user", parts=function_results_list))

    # We've used too many iterations
    print(f"Agent has reached maximum iterations (20)")
    exit(1)

if __name__ == "__main__":
    main()
