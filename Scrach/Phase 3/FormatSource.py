from ddgs import DDGS
def format_souce(question):
    results = DDGS().text(question, max_results=10)
    formated_results = []
    for x,y in enumerate(results, start=1):
        title = y["title"]
        url = y["href"]
        description = y["body"]
        source = f"[{x}] Title: {title}\nULR: {url}\nDescription: {description[:5000]}"
        formated_results.append(source)
    return "\n\n".join(formated_results)
# results = DDGS().text(userinput,max_results=10)
# clean_answer_string = format_souce(results)
# print(clean_answer_string)
# print(type(clean_answer_string))