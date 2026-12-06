
import ollama

response = ollama.chat(
    model="llama3.1:8b",
    messages=[
        {
            "role": "system",
            "content": "You are Omega, a concise assistant."
        },
        {
            "role":"user",
            "content":"what's my name",
        }
    ],
    options={
        "temperature": 1.2
    }
)

print(response.message.content)
