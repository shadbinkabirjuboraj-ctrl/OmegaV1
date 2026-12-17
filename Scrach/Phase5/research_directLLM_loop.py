import ollama

from Scrach.Phase5.config import research_directLLM_system_prompt

def research_directLLM_loop(response_omega, round_num, conversation_history, question):
    temp_history = []
    temp_history.append({"role": "system", "content": research_directLLM_system_prompt})
    userinput = f"""
    Conversation: {conversation_history[-3:]}
    Question: {question}
    Response: {response_omega}
    """
    temp_history.append({"role": "user", "content": userinput})
    try:
        if round_num <= 3:
            r = ollama.chat(
                model="llama3.1:8b",
                messages=temp_history,
                options={
                    "temperature": 0,
                    "num_ctx": 2048,
                    "num_predict": 10
                }
            )
            response_omega_research = r.message.content
            return response_omega_research
        return "continue"
    except Exception as e:
        print(f"Reviewer error: {e}")
        return None