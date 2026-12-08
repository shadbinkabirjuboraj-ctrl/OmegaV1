
from ddgs import DDGS
import requests
import trafilatura

def download_page(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            clean_response = trafilatura.extract(r.text)
            if clean_response is None:
                # print("No response")
                return None
            elif len(clean_response) < 200:
                # print(f"No proper response from {url}")
                return None
            return clean_response[:3000]
        # print(f"Unexpected response: {r.status_code}")
        return None
    except Exception as e:
        # print(f"Error: {e}")
        return None

def search_page(search):
    try:
        results = DDGS().text(search, max_results=10)
        result_list = []
        for x in results:
            search_url = x["href"]
            search_tile = x["title"]
            search_description = x["body"]
            url_to_download_function = download_page(search_url)
            if url_to_download_function is not None:
                result_list.append(
                    {
                        "Title": search_tile,
                        "Description": search_description[:500],
                        "URL": search_url,
                        "Text": url_to_download_function            }
                )
        return result_list
    except Exception as e:
        print(f"Error: {e}")
        return []

if __name__ == "__main__":
    user_input = input("Enter a message: ")
    final_clean_result_list = search_page(user_input)
    count = 1
    for x in final_clean_result_list:
        print("===" * 50)
        print(f"{count}.")
        for y,z in x.items():
            print(f"{y}: {z}")
        count += 1