import requests

response = requests.get('https://opennetworking.org/software-defined-standards/overview/')
print(response.status_code)
print(response.text[: 200])