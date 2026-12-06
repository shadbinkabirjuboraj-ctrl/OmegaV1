import ollama

print("To exit the chat type 'exit' ")
messages = []


messages.append({
    "role": "system", "content": "You are Omega, a concise assistant."
})

messages.append({
    "role": "user","content": "My name is Shadbin."
})

response = ollama.chat(
    model="llama3.1:8b",
    messages=messages
)

messages.append({
    "role": "assistant",
    "content": response.message.content
})

while True:
    userinput = input("Enter a message: ")

    if userinput == "exit":
        break
    else:

        messages.append({
            "role": "user", "content": userinput})

        response = ollama.chat(
            model="llama3.1:8b",
            messages=messages
        )
        messages.append({
            "role": "assistant",
            "content": response.message.content
        })


for x in messages:
    print(x)