import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env file explicitly
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError(
        "OPENAI_API_KEY not found. "
        "Please set it in a .env file or environment variables."
    )

client = OpenAI(api_key=api_key)

def call_llm(prompt: str, model="gpt-5.2"):
    response = client.responses.create(
        model=model,
        input=prompt
    )
    return response.output_text
