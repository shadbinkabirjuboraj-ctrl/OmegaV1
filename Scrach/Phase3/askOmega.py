import ollama
from Prompt import SYSTEM_PROMPT, USER_DETAILS
from FormatSource import format_souce
# from test_question import test_questions_1

messages = [{"role": "system","content": USER_DETAILS}]
source_list = []

def askOmegaSource(question):
    try:
        clean_text_str = format_souce(question)
        combined_text = (question + clean_text_str)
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
        source_list.append(clean_text_str)
        last_response = r.message.content
        return last_response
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
            response_source = askOmegaSource(userinput)
            print(response_source)
            # for x,y in enumerate(test_questions_1, start=1):
            #     response_souce = askOmegaSource(y)
            #     with open("test3_answers.txt", "a") as f:
            #         f.write(f"{x}. {response_souce}\n")
            #     print(f"{x}. {response_souce}\n")
        elif userinput is not None:
            response_user = askOmegaUser(userinput)
            print(response_user)
    except Exception as e:
        print(f"Erorr: {e}")