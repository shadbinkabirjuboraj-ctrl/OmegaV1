import ollama

from Scrach.Phase5.History_Untils import recent_history
from Scrach.Phase5.config import research_directLLM_system_prompt,NUM_CTX

def research_directLLM_loop(response_omega, round_num, conversation_history, question):
    temp_history = []
    temp_history.append({"role": "system", "content": research_directLLM_system_prompt})
    userinput = f"""
    Conversation: {recent_history(conversation_history)}
    Question: {question}
    Response: {response_omega}
    """
    temp_history.append({"role": "user", "content": userinput})
    try:
        if round_num < 2:
            r = ollama.chat(
                model="llama3.1:8b",
                messages=temp_history,
                options={
                    "temperature": 0,
                    "num_ctx": NUM_CTX,
                    "num_predict": 10
                }
            )
            response_omega_research = r.message.content
            print(f"Round: {round_num}")
            return response_omega_research
        return "continue"
    except Exception as e:
        print(f"Reviewer error: {e}")
        return None