import ollama
from Scrach.Phase5.config import rewrite_system_prompt, NUM_CTX
from Scrach.Phase5.History_Untils import recent_history

def rewrite_query(question, conversation_history):
    temp_history = []
    temp_history.append({ "role": "system" , "content": rewrite_system_prompt })
    user_message = f"""
    recent conversation history:
    {recent_history(conversation_history)}
    
    Latest message:
    {question}
    """
    temp_history.append({"role": "user", "content": user_message})
    try:
        r = ollama.chat(
            model="llama3.1:8b",
            messages=temp_history,
            options={
                "temperature": 0,
                "num_ctx": NUM_CTX,
            }
        )
        clear_question = r.message.content.strip()
        return clear_question
    except Exception as e:
        print(f'Error: {e}')
        return None
