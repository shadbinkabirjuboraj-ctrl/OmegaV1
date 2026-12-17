import ollama
from Scrach.Phase5.config import research_search_system_prompt

def research_search_loop(sources, rewrite_question, round_num):
    if round_num <= 3:
        temp_history = []
        temp_history.append({"role": "system", "content": research_search_system_prompt})
        userinput = f"""
                        question:
                        {rewrite_question}
        
                        source:
                        {sources}
                        """
        temp_history.append({"role": "user", "content": userinput})
        try:
            r = ollama.chat(
                model="llama3.1:8b",
                messages=temp_history,
                options={
                    "temperature": 0,
                    "num_ctx": 2048,
                    "num_predict": 10
                }
            )
            print(f"Searching the SourcesRound: {round_num}")
            if len(r.message.content.split()) > 1:
                print(f"Reviewing the aqquired sources")

            return r.message.content
        except Exception as e:
            print(f"Error: {e}")
            return None
    else:
        return "continue"