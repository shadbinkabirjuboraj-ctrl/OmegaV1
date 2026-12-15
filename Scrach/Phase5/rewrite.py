import ollama
from Scrach.Phase5.config import rewrite_system_prompt
def rewrite_query(question, conversation_history):
    history = []
    history.append({ "role": "system" , "content": rewrite_system_prompt })
    user_message = f"""
    Conversation history:
    {conversation_history}
    
    Latest message:
    {question}
    """
    history.append({"role": "user", "content": user_message})
    try:
        r = ollama.chat(
            model="llama3.1:8b",
            messages=history,
            options={
                    "temperature": 0,
                }
        )
        clear_response = r.message.content.strip()
        return clear_response
    except Exception as e:
        print(f'Error: {e}')
        return None
question = "What the weather today?"
conversation_history = """
User: Explain RTX 3050.
Assistant: It is an NVIDIA graphics card.
"""
result = rewrite_query(question, conversation_history)
print(result)