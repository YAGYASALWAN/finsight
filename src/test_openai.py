print("FinSight test script started")
import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY was not found in the .env file")

client = OpenAI(api_key=api_key)


def ask_llm(question: str) -> str:
    response = client.responses.create(
        model="gpt-5.6",
        input=question,
    )

    return response.output_text


if __name__ == "__main__":
    question = "Explain EBITDA in two simple sentences."
    answer = ask_llm(question)

    print(answer)