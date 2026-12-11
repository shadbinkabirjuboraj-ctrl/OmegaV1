from ddgs import DDGS
import trafilatura, requests

def article(question):
    try:
        texts = DDGS().text(question, max_results=10)
        formated_texts = []
        for num, x in enumerate(texts, start=1):
            url = x["href"]
            respose = requests.get(url,headers={"User-Agent": "Mozilla/5.0"},)
            if respose.status_code == 200:
                htmp_text = respose.text
                clean_text = trafilatura.extract(htmp_text)
                if clean_text:
                    formated_texts.append(
                        {
                            "Source": num,
                            "Title": x["title"],
                            "URL": x["href"],
                            "CleanText": clean_text,
                        }
                    )
            else:
                # print(f"Error {respose.status_code}")
                return None
        return formated_texts
    except Exception as e:
        # print(f"Error: {e}")
        return []