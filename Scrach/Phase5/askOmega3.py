import ollama
from Scrach.Phase5.main_phase5 import main_format
from Scrach.Phase5.OmegaHistory import messages,source_list
# from VectorStore import client

def askOmegaUser(question,history):
    try:
        response_from_omega_main = main_format(question,history)
        return response_from_omega_main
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
        elif userinput is not None:
            final_response = askOmegaUser(userinput, messages)
            if final_response is not None:
                messages.append({"role": "user", "content": userinput})
                messages.append({"role": "assistant", "content": final_response})
            print(final_response)
    except Exception as e:
        print(f"Erorr: {e}")