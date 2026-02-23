import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is not defined")

parser = argparse.ArgumentParser(description="ChatBot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

client = genai.Client(api_key=api_key)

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

if args.verbose:
    print(f"User prompt: {args.user_prompt}")

    print(f"Prompt tokens: \n{usage_metadata.prompt_token_count}")
    print(f"Response tokens: \n{usage_metadata.candidates_token_count}")

if ai_response.function_calls:
    for function_call in ai_response.function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")
else:
    print(f"Response: \n{ai_response.text}")
