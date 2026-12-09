from ddgs import DDGS
from Prompt import *

def get_response(user_input):
    try:
        results = DDGS().text(user_input, max_results=5)
        return results
    except Exception as e:
        print(f"Error: {e}")
        return []
user_input = input("Enter a message: ")

results = get_response(user_input)
for x in results:
    print(f"Title: {x['title']}")
    print(f"Description: {x['body']}")
    print(f"URL: {x['href']}")