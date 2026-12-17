import requests
import os
import json
from dotenv import load_dotenv

load_dotenv(override=True)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

BASE_URL = f"https://api.telegram.org/bot{TOKEN}"

offset = 0


# Receive Telegram updates
def get_updates():

    global offset

    response = requests.get(
        f"{BASE_URL}/getUpdates",
        params={
            "offset": offset,
            "timeout": 30,
            "allowed_updates": json.dumps(
                ["message", "callback_query"]
            )
        },
        timeout=40
    )

    response.raise_for_status()

    return response.json().get("result", [])


# Send text message
def send_message(text):

    response = requests.post(
        f"{BASE_URL}/sendMessage",
        json={
            "chat_id": CHAT_ID,
            "text": text
        },
        timeout=30
    )

    response.raise_for_status()


# Receive user prompt
def receive_prompt():

    global offset

    send_message("Please enter your image prompt.")

    print("Waiting for user prompt...", flush=True)

    while True:

        for update in get_updates():

            offset = update["update_id"] + 1

            message = update.get("message", {})

            chat_id = str(message.get("chat", {}).get("id"))

            if chat_id != CHAT_ID:
                continue

            prompt = message.get("text", "").strip()

            if prompt and not prompt.startswith("/"):

                return prompt


# Send generated image with buttons
def send_image(image_path, caption):

    buttons = {
        "inline_keyboard": [
            [
                {
                    "text": "✅ Approve",
                    "callback_data": "approve"
                },
                {
                    "text": "❌ Reject",
                    "callback_data": "reject"
                }
            ]
        ]
    }

    with open(image_path, "rb") as image:

        response = requests.post(
            f"{BASE_URL}/sendPhoto",
            files={"photo": image},
            data={
                "chat_id": CHAT_ID,
                "caption": caption,
                "reply_markup": json.dumps(buttons)
            },
            timeout=60
        )

    response.raise_for_status()

    return response.json()["result"]["message_id"]


# Wait for approval
def wait_for_approval(message_id):

    global offset

    print("Waiting for approval...", flush=True)

    while True:

        for update in get_updates():

            offset = update["update_id"] + 1

            callback = update.get("callback_query")

            if not callback:
                continue

            if str(callback["from"]["id"]) != CHAT_ID:
                continue

            message = callback.get("message", {})

            if message.get("message_id") != message_id:
                continue

            decision = callback.get("data")

            if decision not in ["approve", "reject"]:
                continue

            requests.post(
                f"{BASE_URL}/answerCallbackQuery",
                json={
                    "callback_query_id": callback["id"]
                },
                timeout=15
            ).raise_for_status()

            # Remove buttons after decision
            requests.post(
                f"{BASE_URL}/editMessageReplyMarkup",
                json={
                    "chat_id": CHAT_ID,
                    "message_id": message_id,
                    "reply_markup": {
                        "inline_keyboard": []
                    }
                },
                timeout=15
            )

            return decision