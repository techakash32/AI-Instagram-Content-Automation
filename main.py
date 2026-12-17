import time
import traceback

from telegram_bot import (
    receive_prompt,
    send_message,
    send_image,
    wait_for_approval
)

from groq_generator import enhance_prompt
from image_generator import generate_image
from image_uploader import upload_image
from instagram_publisher import publish_post


while True:

    try:

        prompt = receive_prompt()

        print("User Prompt:", prompt)

        send_message("Enhancing your prompt...")

        enhanced_prompt = enhance_prompt(prompt)

        send_message("Generating image...")

        image_path = generate_image(enhanced_prompt)

        message_id = send_image(
            image_path,
            "Approve this Instagram post?"
        )

        decision = wait_for_approval(message_id)

        if decision == "approve":

            send_message("Uploading image...")

            image_url = upload_image(image_path)

            print("Image URL:", image_url)

            send_message("Publishing to Instagram...")

            post_id = publish_post(image_url, prompt)

            send_message(
                f"Successfully published on Instagram!\n"
                f"Post ID: {post_id}"
            )

        elif decision == "reject":

            send_message("Post rejected. Try again.")

    except KeyboardInterrupt:

        print("Bot stopped.")
        break

    except Exception:

        traceback.print_exc()

        print("Restarting in 5 seconds...")

        time.sleep(5)