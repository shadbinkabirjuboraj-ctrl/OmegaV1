def recent_history(history, turns=2):
    chat = []
    for message in history:
        if message["role"] != "system":
            chat.append(message)

    text = ""
    for message in chat[-turns * 2:]:
        text += f"{message['role']}: {message['content'][:300]}\n"
    return text or "none"