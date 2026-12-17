import requests
import os
from dotenv import load_dotenv

load_dotenv(override=True)

TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN", "").strip()
USER_ID = os.getenv("INSTAGRAM_USER_ID")
VERSION = os.getenv("INSTAGRAM_API_VERSION")
BASE_URL = os.getenv("INSTAGRAM_API_BASE")

url = f"{BASE_URL}/{VERSION}/{USER_ID}"

response = requests.get(
    url,
    headers={
        "Authorization": f"Bearer {TOKEN}"
    },
    params={
        "fields": "id,username"
    },
    timeout=30
)

print("Status:", response.status_code)
print(response.json())