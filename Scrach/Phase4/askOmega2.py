import ollama
from Scrach.Phase3.Prompt import SYSTEM_PROMPT, USER_DETAILS
from main_formated import Final_formated_source
from VectorStore import client
# from TestQuestions import test_questions

messages = [{"role": "system","content": USER_DETAILS}]
source_list = []

def askOmegaSource(question):
    try:
        clean_text_str, collection_name = Final_formated_source(question)
        clean_text = clean_text_str
        source_list.append(clean_text_str)
        combined_text = (question + clean_text)
        messages.append({"role": "user","content": combined_text})
        temp_message = messages.copy()
        temp_message.append({"role": "system","content": SYSTEM_PROMPT})
        r = ollama.chat(
            model="llama3.1:8b",
            messages= temp_message,
            options={
                "temperature": 0.2,
                "num_ctx": 4096
            }
        )
        messages.append({"role" : "assistant","content" : r.message.content })
        last_response = r.message.content
        return last_response, collection_name
    except Exception as e:
        print(f"Error: {e}")
        return None

def askOmegaUser(question):
    try:
        messages.append({"role": "user","content": question})
        r = ollama.chat(
            model="llama3.1:8b",
            messages= messages,
            options={
                "temperature": 0.2,
                "num_ctx": 4096
            }
        )
        messages.append({"role" : "assistant","content" : r.message.content })
        last_response = r.message.content
        return last_response
    except Exception as e:
        print(f"Error: {e}")
        return None

while True:
    try:
        userinput = input(f"Enter your question: ")
        if "/exit" in userinput:
            print("Goodbye")
            break
        elif "/history" in userinput:
            for x in messages:
                print(x)
        elif "/sourcelist" in userinput:
            for x,y in enumerate(source_list, start=1):
                print(f"{x}. {y}")
                print("===" *50)
                print("===" *50)
                print("===" *50)
        elif "/source" in userinput:
            response, collection_name = askOmegaSource(userinput)
            response_source = response
            print(response_source)
            client.delete_collection(name=collection_name)
            # for x,y in enumerate(test_questions, start=1):
            #     response_source = askOmegaSource(y)
            #     with open("test_answers1.txt", "a") as f:
            #         f.write(f"QUESTION: {x}\n" + response_source + "\n" +"=+#="*50 +"\n")
            #     print(response_source)
        elif userinput is not None:
            response_user = askOmegaUser(userinput)
            print(response_user)
    except Exception as e:
        print(f"Erorr: {e}")