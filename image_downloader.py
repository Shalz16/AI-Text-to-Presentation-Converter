import requests
import os


PEXELS_API_KEY = "n8w7j6xkIyQhBeyVAjbqdkbUHRW0u6Ikr8lrVFaACzhX2b4r3x5J3QQz"


def download_image(topic):

    os.makedirs("images", exist_ok=True)

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    url = f"https://api.pexels.com/v1/search?query={topic}&per_page=1"

    try:

        response = requests.get(url, headers=headers)

        data = response.json()

        if len(data["photos"]) == 0:
            return None

        image_url = data["photos"][0]["src"]["medium"]

        image_data = requests.get(image_url).content

        filename = f"images/{topic.replace(' ', '_')}.jpg"

        with open(filename, "wb") as f:
            f.write(image_data)

        return filename

    except Exception as e:

        print("Image Download Error:", e)

        return None