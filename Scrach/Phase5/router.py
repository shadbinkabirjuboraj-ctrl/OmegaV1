import ollama
from oauthlib.uri_validate import query

from Scrach.Phase5.config import router_system_prompt, search_system_prompt, NUM_CTX
from Scrach.Phase5.OmegaHistory import messages, source_list
from Scrach.Phase5.research_directLLM_loop import research_directLLM_loop
from Scrach.Phase5.research_search_loop import research_search_loop
from Scrach.Phase4.main_formated import Final_formated_source
from Scrach.Phase4.VectorStore import client
from Scrach.Phase5.History_Untils import recent_history

def search(rewrite_question):
    temp_history = []
    temp_history.append({"role": "system", "content": search_system_prompt})
    query = rewrite_question
    for x in range(2):
        formated_source, collection_name = Final_formated_source(query)
        client.delete_collection(collection_name)
        if x == 1:
            break
        review_from_loop = research_search_loop(formated_source, query)
        if review_from_loop is None or "redo" not in review_from_loop.lower():
            break
        try:
            r = ollama.chat(
                model="llama3.1:8b",
                messages= [{"role": "user",
                            "content": f"Write a different web search query for: {query}\nReply with the query only."}],
                options={
                    "temperature": 0,
                    "num_ctx": NUM_CTX,
                }
            )
            query = r.message.content
        except Exception as e:
            print(f"Error: {e}")
            return None

    source_list.append(formated_source)
    userinput = f"""
                question:
                {rewrite_question}

                source:
                {formated_source}
                """
    temp_history.append({"role": "user", "content": userinput})

    try:
        r = ollama.chat(
            model="llama3.1:8b",
            messages=temp_history,
            options={
                "num_ctx": NUM_CTX,
                "num_predict": 512,
            }
        )
        return r.message.content
    except Exception as e:
        print(f"Error: {e}")
        return None

def direct_LLM(question, round_num=1):
    try:
        messages.append({"role": "user", "content": question})
        r = ollama.chat(
            model="llama3.1:8b",
            messages=messages,
            options={
                "num_ctx": NUM_CTX,
                "num_predict": 512
            }
        )
        response_omega_direct = r.message.content
        review_from_loop = research_directLLM_loop(response_omega_direct, round_num, messages, question)

        if review_from_loop is None or "redo" not in review_from_loop.lower():
            return response_omega_direct
        return direct_LLM(review_from_loop, round_num + 1)
    except Exception as e:
        print(f'Error: {e}')
        return None

def router_query(question, conversation_history): #user the conversation history from omega later
    temp_history = []
    temp_history.append({"role": "system", "content": router_system_prompt})
    userinput = f"""
        conversation history:
        {recent_history(conversation_history)}
        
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
                "num_ctx": NUM_CTX,
                "num_predict": 20
            }
        )
        strict_response = r.message.content.strip()
        return strict_response

    except Exception as e:
        print(f'Error: {e}')
        return None