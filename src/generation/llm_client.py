import os
from dotenv import load_dotenv
from google import genai


load_dotenv()


MODEL_NAME = "models/gemini-3.6-flash"


class LLMClient:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found. Please add it to the .env file."
            )

        self.client = genai.Client(
            api_key=api_key
        )

    def generate(self, prompt):

        try:

            response = self.client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            return response.text

        except Exception as e:

            error_message = str(e)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                return (
                    "The AI service is temporarily unavailable due to "
                    "high demand. Please try again in a moment."
                )

            if "429" in error_message:

                return (
                    "The AI service has temporarily reached its usage limit. "
                    "Please try again later."
                )

            return (
                "The AI service encountered an unexpected error. "
                "Please try again."
            )