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

messages = [
    {"role": "system", "content": personality}
]

while True:
    try:
        user_input = input("You: ")

        if not user_input.strip():
            continue

        if user_input.lower() in ["exit", "quit"]:
            print("Agent: Shutting down.")
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        reply = response.choices[0].message.content

        print("Agent:", reply)
        
        messages.append({"role": "assistant", "content": reply})

    except KeyboardInterrupt:
        print("\nAgent: Session interrupted. Exiting cleanly.")
        break

    except Exception as e:
        print(f"Agent Error: {e}")
        if messages and messages[-1]["role"] == "user":
            messages.pop()



   