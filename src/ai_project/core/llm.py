import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

llm_client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

messages = [{
    "role": "system",
    "content": """You are a JSON extractor and JSON parser. Based on user query provide the Output in strictly JSON output.
"""
}]

while True:
    user_query = input("Enter your Question: ")
    if user_query == "exit" or user_query == "clear": 
        break

    user_message_obj = {
        "role": "user",
        "content": user_query
    }
    chat_completion = llm_client.chat.completions.create(
        messages=[*messages, user_message_obj],
        model="openai/gpt-oss-20b",
    )

    assistant_message_obj = {
        "role": chat_completion.choices[0].message.role,
        "content": chat_completion.choices[0].message.content
    }

    messages.extend([user_message_obj, assistant_message_obj])
    print("<=====================>")
    print("\n" + chat_completion.choices[0].message.content + "\n")
    print("<=====================>")


