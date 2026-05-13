import cohere
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("COHERE_API_KEY")

# Increase timeout
http_client = httpx.Client(
    verify=False,
    timeout=60.0
)

co = cohere.Client(
    api_key,
    httpx_client=http_client
)

def ask_Ai(message, history=[]):
    chat_history = []

    for chat in history:

        chat_history.append({
            "role": "USER",
            "message": chat["user_message"]
        })

        chat_history.append({
            "role": "CHATBOT",
            "message": chat["bot_reply"]
        })


    response = co.chat(
        model="command-r-plus-08-2024",
        message=message,
         chat_history=chat_history
    )

    return response.text


# try:
#     rs = ask_Ai("terraform")
#     print(rs)

# except Exception as e:
#     print("Error:", e)