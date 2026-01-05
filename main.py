import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from functions.call_function import available_functions, call_function


MODEL = "gemini-2.5-flash"


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true",
                        help="Enable verbose output")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not found")

    messages = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)]),
    ]

    client = genai.Client(api_key=api_key)
    config = types.GenerateContentConfig(
        system_instruction=system_prompt,
        tools=[available_functions],
    )

    for _ in range(20):
        response = client.models.generate_content(
            model=MODEL,
            contents=messages,
            config=config,
        )

        for candidate in response.candidates or []:
            messages.append(candidate.content)

        if args.verbose:
            if response.usage_metadata is None:
                raise RuntimeError("usage metadata is missing")

            meta = response.usage_metadata
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {meta.prompt_token_count}")
            print(f"Response tokens: {meta.candidates_token_count}")

        # If there are function calls, there will not be text (supposedly)
        if response.function_calls is None:
            print(response.text)
            return

        function_results = []
        for f in response.function_calls:
            function_call_result = call_function(f, args.verbose)
            if len(function_call_result.parts) == 0:
                raise RuntimeError("empty result parts")

            part = function_call_result.parts[0]
            if part.function_response is None:
                raise RuntimeError("empty function response")
            if part.function_response.response is None:
                raise RuntimeError("empty function response response")

            function_results.append(part)
            if args.verbose:
                print(f"-> {part.function_response.response}")

        messages.append(types.Content(role="user", parts=function_results))

    print("reached maximum iterations")
    exit(1)


if __name__ == "__main__":
    main()
