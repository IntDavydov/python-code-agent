import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

def main():
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not defined")

    parser = argparse.ArgumentParser(description="ChatBot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)
    for i in range(20):
        should_continue = generate_content(client, messages, args.verbose, args.user_prompt)
        
        if not should_continue:
            break

        if(i == 19):
            print("Error: Too many tool rotations (infinite loop protection)")
            sys.exit(1)

def generate_content(client, messages, verbose, user_prompt):
    ai_response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    usage_metadata = ai_response.usage_metadata
    
    

    if not usage_metadata:
        raise RuntimeError("Gemini is not responding.")
    
    if ai_response.candidates:
        messages.append(ai_response.candidates[0].content)
    
    if verbose:
        print(f"User prompt: {user_prompt}")

        print(f"Prompt tokens: \n{usage_metadata.prompt_token_count}")
        print(f"Response tokens: \n{usage_metadata.candidates_token_count}")

    if not ai_response.function_calls:
        print(f"Response: \n{ai_response.text}")
        return False
    

    function_responses = []
    for function_call in ai_response.function_calls: 
        function_call_result = call_function(function_call, verbose)
        
        if not function_call_result.parts:
            raise Exception("Error: responded with empty parts")

        if not function_call_result.parts[0].function_response:
            raise Exception("Error: responded with no function response")

        if not function_call_result.parts[0].function_response.response:
            raise Exception("Error: responded without function result")
        
        function_responses.append(function_call_result.parts[0])

        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

    messages.append(types.Content(role="user", parts=function_responses))

    return True

if __name__ == "__main__":
    main()
