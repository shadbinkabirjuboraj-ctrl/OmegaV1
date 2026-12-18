from Scrach.Phase5.OmegaHistory import messages
from Scrach.Phase5.main_phase5 import main_format


def run_omega(question):
    try:
        # Remember the history length before running Omega
        previous_length = len(messages)

        # Run the existing Phase 5 pipeline
        response = main_format(question, messages)

        # The direct LLM route already adds the user message.
        # The search route does not, so add it if necessary.
        new_messages = messages[previous_length:]

        user_message_added = False

        for message in new_messages:
            if message["role"] == "user" and message["content"] == question:
                user_message_added = True
                break

        if not user_message_added:
            messages.append({
                "role": "user",
                "content": question
            })

        # Save Omega's final response
        if response is not None:
            messages.append({
                "role": "assistant",
                "content": response
            })

        return {
            "answer": response,
            "error": None
        }

    except Exception as e:
        return {
            "answer": None,
            "error": str(e)
        }
