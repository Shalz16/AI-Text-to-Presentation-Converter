import requests

url = "https://image.pollinations.ai/prompt/Artificial Intelligence"

response = requests.get(url)

with open("test.jpg", "wb") as f:
    f.write(response.content)

print("Image Downloaded Successfully")