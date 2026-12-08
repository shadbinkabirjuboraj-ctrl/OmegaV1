import requests

response = requests.get("https://i.pinimg.com/736x/f7/0d/e7/f70de7b94e14a65578facc8f9d18f4bf.jpg")
# print(response)
with open("../test.png", "wb") as f:
    f.write(response.content)