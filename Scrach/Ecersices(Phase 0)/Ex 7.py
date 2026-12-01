import requests

response = requests.get("https://www.w3schools.com/python/default.asp")
print(response.text[:200])