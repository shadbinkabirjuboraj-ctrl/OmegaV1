import ollama

print("!!COMMANDS!!\n1. To exit type '/exit'\n2. To clear type '/clear'\n3. To check history type '/history'")
messages = []


messages.append({
    "role": "system", "content": "You are Omega, a concise assistant."
})

messages.append({
    "role": "user","content": "My name is Shadbin."
})
try:
    response = ollama.chat(
        model="llama3.1:8b",
        messages=messages
    )

    messages.append({
        "role": "assistant",
        "content": response.message.content
    })
    print(response.message.content)
except Exception as e:
    messages.pop()
    print(f"Error: {e}")

while True:
    userinput = input("Enter a message: ")

    if "/exit" in userinput.split():
        print("Goodbye")
        break
    elif "/history" in userinput.split():
        for message in messages:
            print(message)
    elif "/clear" in userinput.split():
        del messages[1:]
        print(f"The messages has been cleared.")
    else:
        messages.append({
            "role": "user", "content": userinput})
        try:
            response = ollama.chat(
                model="llama3.1:8b",
                messages=messages,
                stream=True,
                options={
                    "stream": True,
                    "temperature": 1.2
                }
            )
            full_response = ""
            for x in response:
                print(x.message.content, end="", flush=True)
                full_response += x.message.content
            print()
            messages.append({
                "role": "assistant",
                "content": full_response
            })

        except Exception as e:
            messages.pop()
            print(f"Error: {e}")