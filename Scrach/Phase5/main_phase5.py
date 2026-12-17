from Scrach.Phase5.rewrite import rewrite_query
from Scrach.Phase5.router import router_query, search, direct_LLM

def main_format(question, conversation_history):
    router_decision = router_query(question, conversation_history)
    print(f"Router decision: {router_decision!r}")

    if router_decision == "search":
        clear_question = rewrite_query(question, conversation_history)
        print(f"Clear question: {clear_question!r}")
        return search(clear_question)
    elif router_decision == "direct_LLM":
        return direct_LLM(question)
    else:
        print(f"Unexpected router decision: {router_decision}")
        return None

