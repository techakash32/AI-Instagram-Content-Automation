import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = os.getenv("GROQ_MODEL")


def enhance_prompt(prompt):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """
                You are a professional image prompt engineer.
                Enhance the user's prompt for Instagram image generation.

                Include:
                - Detailed subject
                - Professional lighting
                - Background
                - Composition
                - High-quality visuals
                - Square 1:1 aspect ratio

                Return only the enhanced image prompt.
                """
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_completion_tokens=500
    )

    return response.choices[0].message.content