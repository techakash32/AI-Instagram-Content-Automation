import requests
import os
import time
from urllib.parse import quote
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("POLLINATIONS_API_KEY")


def generate_image(prompt):

    print("Image generation started...", flush=True)

    start = time.time()

    url = f"https://gen.pollinations.ai/image/{quote(prompt, safe='')}"

    response = requests.get(
        url,
        headers={
            "Authorization": f"Bearer {API_KEY}"
        },
        params={
            "width": 768,
            "height": 768,
            "model": "flux",
            "seed": int(time.time())
        },
        timeout=(10, 180)
    )

    print("Status Code:", response.status_code)

    response.raise_for_status()

    if not response.headers.get("Content-Type", "").startswith("image/"):
        raise ValueError("API did not return an image")

    with open("generated_image.jpg", "wb") as file:
        file.write(response.content)

    print("Time taken:", round(time.time() - start, 2), "seconds")

    return "generated_image.jpg"