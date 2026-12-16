import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

MEMORY_FILE = "memory.json"
MODEL = "openai/gpt-oss-120b"

personality = """
You are Prototype No. 1, a sharp, intelligent personal assistant.
Give clear, direct answers without fluff.
Adapt to the user's style and remember their preferences.
"""

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return [{"role": "system", "content": personality}]

def save_memory(messages):
    with open(MEMORY_FILE, "w") as f:
        json.dump(messages, f, indent=4)

messages = load_memory()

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
        save_memory(messages)

    except KeyboardInterrupt:
        print("\nAgent: Session interrupted. Exiting cleanly.")
        break

    except Exception as e:
        print(f"Agent Error: {e}")
        if messages and messages[-1]["role"] == "user":
            messages.pop()
