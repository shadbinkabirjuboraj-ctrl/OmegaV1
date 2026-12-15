import ollama
from Scrach.Phase5.config import router_system_prompt

def router_query(rewite_question, conversation_history): #user the conversation history from omega later
    history = []
    history.append({"role": "system", "content": router_system_prompt})
    user_message = f"""
        Conversation history:
        {conversation_history}

        Latest message:
        {rewite_question}
        """
    try:
        r = ollama.chat(
            model="llama3.1:8b",
            messages=history,
            options={
                "temperature": 0,
            }
        )
        strict_response = r.message.content.strip()
        return strict_response

    except Exception as e:
        print(f'Error: {e}')
        return None

def search(rewrite_question):
    pass


def direct_LLM(rewite_question):
    pass