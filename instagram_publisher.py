import requests
import os
import time
from dotenv import load_dotenv

load_dotenv(override=True)

TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN")
USER_ID = os.getenv("INSTAGRAM_USER_ID")
VERSION = os.getenv("INSTAGRAM_API_VERSION")
BASE = os.getenv("INSTAGRAM_API_BASE")

BASE_URL = f"{BASE}/{VERSION}"

HEADERS = {
    "Authorization": f"Bearer {TOKEN}"
}


def publish_post(image_url, caption):

    # Create media container
    response = requests.post(
        f"{BASE_URL}/{USER_ID}/media",
        headers=HEADERS,
        data={
            "image_url": image_url,
            "caption": caption
        },
        timeout=60
    )

    response.raise_for_status()

    creation_id = response.json()["id"]

    print("Media Container:", creation_id)

    # Wait until media is ready
    for i in range(20):

        response = requests.get(
            f"{BASE_URL}/{creation_id}",
            headers=HEADERS,
            params={"fields": "status_code"},
            timeout=30
        )

        response.raise_for_status()

        status = response.json()["status_code"]

        print("Media Status:", status)

        if status == "FINISHED":
            break

        if status in ["ERROR", "EXPIRED"]:
            raise RuntimeError(f"Media failed: {status}")

        time.sleep(5)

    else:
        raise TimeoutError("Media processing timed out")

    # Publish media
    response = requests.post(
        f"{BASE_URL}/{USER_ID}/media_publish",
        headers=HEADERS,
        data={"creation_id": creation_id},
        timeout=60
    )

    response.raise_for_status()

    post_id = response.json()["id"]

    print("Instagram Post ID:", post_id)

    return post_id