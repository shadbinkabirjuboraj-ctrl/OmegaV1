from ddgs import DDGS
import requests
import trafilatura

def download_page(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers)
        print(f"Status code: {r.status_code}")
        if r.status_code == 200:
            clean_response = trafilatura.extract(r.text)
            if clean_response is None:
                return None
            elif len(clean_response) < 200:
                return None
            print("--" * 20)
            return clean_response[:300]
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None
"""
Fix the search_page function. as if now the uppeer function is working. sort it out slowly
"""
def search_page(search):
    results = DDGS().text(search, max_results=3)
    for x in results:
        search_url = x["href"]
        result = download_page(search_url)
        return result
user_input = input("Enter a message: ")
result = search_page(user_input)