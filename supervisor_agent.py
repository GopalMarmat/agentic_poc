from llm_client import call_llm
from agents import open_youtube, open_mailbox,open_whatsapp


def supervisor(user_query):

    system_prompt = """
You are a supervisor AI.

Your job is to decide which agent should handle the user request.

Agents available:
1. youtube_agent -> if user wants to open youtube
2. mail_agent -> if user wants to open email or mailbox
3. general_chat -> for normal conversation
4. whatsapp_agent -> if user wants to open whatsapp 

Return ONLY one label:
youtube_agent
mail_agent
general_chat
whatsapp_agent
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_query}
    ]

    decision = call_llm(messages).strip().lower()

    print("Supervisor Decision:", decision)

    if "youtube" in decision:
        open_youtube()
        return "You-Tube Application launch"

    elif "mail" in decision:
        open_mailbox()
        return "Mailbox Application launch"
    elif "whatsapp" in decision:
        open_whatsapp()
        return "Whatsapp Application launch"

    else:
        return f"General response:, {decision}"
