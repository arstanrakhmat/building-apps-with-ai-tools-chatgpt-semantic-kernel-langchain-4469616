import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

while True:
    user_input = input("Enter a phrase and we will tell you if its happy or sad: ")
    
    if user_input == "exit" or user_input == "quit":
        break
    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=[
            {"role": "system", "content": "You are sentiment classification bot, print out if the user is happy or not"},
            {"role": "user", "content": user_input}
        ],
        temperature=0.7,
        max_tokens=150,
    )

    response_message = response.choices[0].message.content
    print(response_message)
