import os
from dotenv import load_dotenv
from google import genai


MODEL = "gemini-2.5-flash"
PROMPT = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not found")

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model=MODEL, contents=PROMPT)

    if response.usage_metadata is None:
        raise RuntimeError("usage metadata is missing")

    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print(response.text)


if __name__ == "__main__":
    main()
