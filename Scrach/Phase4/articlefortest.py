from ddgs import DDGS
import trafilatura, requests

def article(question):
    try:
        texts = DDGS().text(question, max_results=6)
        # print("DDGS results:", len(texts))
        formated_texts = []
        for num, x in enumerate(texts, start=1):
            try:
                url = x["href"]
                respose = requests.get(url,headers={"User-Agent": "Mozilla/5.0"}, timeout=5)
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
                    continue
            except Exception as e:
                # print(f"URL ERROR: {e}")
                continue
        return formated_texts
    except Exception as e:
        return []