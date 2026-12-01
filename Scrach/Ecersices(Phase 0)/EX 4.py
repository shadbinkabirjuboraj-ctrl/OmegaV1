import json
chat = {'role': 'user', 'context': 'Hello',
        'role': 'AI', 'context': 'How can i help you'}

with open('chat.json', 'w') as f:
    chat_history = json.dump(chat, f, indent=4)

with open('chat.json', 'r') as f:
    chat = json.load(f)
print(chat)