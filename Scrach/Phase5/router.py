import ollama
from Scrach.Phase5.config import router_system_prompt, research_search_system_prompt
from Scrach.Phase5.OmegaHistory import messages
from Scrach.Phase5.research_directLLM_loop import research_directLLM_loop
from Scrach.Phase5.research_search_loop import research_search_loop
from Scrach.Phase4.main_formated import Final_formated_source

def search(rewrite_question, round_num=1):
    temp_history = []
    temp_history.append({"role": "system", "content": research_search_system_prompt})
    formated_source, collection_question = Final_formated_source(rewrite_question)
    review_from_loop = research_search_loop(formated_source)

    if review_from_loop == "continue":
        try:
            userinput = f"""
                    question:
                    {rewrite_question}

                    source:
                    {formated_source}
                    """
            temp_history.append({"role": "user", "content": userinput})
            r = ollama.chat(
                model="llama3.1:8b",
                messages=temp_history
            )
            return r.message.content
        except Exception as e:
            print(f"Error: {e}")
            return None
    else:
        return search(rewrite_question, round_num + 1)

def direct_LLM(question, round_num = 1):
    try:
        temp_history = messages.copy()
        temp_history.append({"role": "user", "content": question})
        r = ollama.chat(
            model="llama3.1:8b",
            messages=temp_history
        )
        response_omega_direct = r.message.content
        review_from_loop = research_directLLM_loop(response_omega_direct, round_num, messages, question)
        if review_from_loop == "continue":
            print(f"Round: {round_num}")
            print(f"Reviewer decision: {review_from_loop}")
            return response_omega_direct
        else:
            return direct_LLM(question, round_num + 1)
    except Exception as e:
        print(f'Error: {e}')
        return None

def router_query(question, conversation_history): #user the conversation history from omega later
    temp_history = []
    temp_history.append({"role": "system", "content": router_system_prompt})
    userinput = f"""
        conversation history:
        {conversation_history}
        
        latest message:
        {question}
        """
    temp_history.append({"role": "user", "content": userinput})
    try:
        r = ollama.chat(
            model="llama3.1:8b",
            messages=temp_history,
            options={
                "temperature": 0,
            }
        )
        strict_response = r.message.content.strip()
        return strict_response

    except Exception as e:
        print(f'Error: {e}')
        return None