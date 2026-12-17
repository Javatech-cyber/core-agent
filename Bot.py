import logging

logging.basicConfig(
    filename="agent.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s")

import os
from groq import Groq
from dotenv import load_dotenv
from memory import load_memory, save_memory

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)


MODEL = "openai/gpt-oss-120b"

with open("prompt.txt", "r") as f:
    personality = f.read()

messages = load_memory(personality)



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
