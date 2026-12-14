import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"

personality = """
You are Prototype No. 1, a sharp, intelligent personal assistant.
Give clear, direct answers without fluff.
Adapt to the user's style and remember their preferences.
"""

user_input = input("You: ")

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": personality},
        {"role": "user", "content": user_input}
    ]
)

reply = response.choices[0].message.content
print("Agent:", reply)
