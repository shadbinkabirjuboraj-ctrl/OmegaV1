import ollama
from httpx import stream

try:
    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {"role": "user", "content": "My name is Shadbin."},
        ],
        stream=True
    )
    for x in response:
        print(x.message.content, end="", flush=True)
except Exception as e:
    print(f"Error: {e}")