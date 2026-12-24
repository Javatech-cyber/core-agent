import logging

logging.basicConfig(
    filename="agent.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s")

import os
import json
from groq import Groq
from dotenv import load_dotenv
from memory import load_memory, save_memory
from tools import get_current_time, save_note, write_file, read_file, TOOLS_SCHEMA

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
            messages=messages,
            tools=TOOLS_SCHEMA,
            tool_choice="auto"
        )

        response_message = response.choices[0].message

        if response_message.tool_calls:
            messages.append(response_message.model_dump(exclude_none=True))

            for tool_call in response_message.tool_calls:
                if tool_call.function.name == "get_current_time":
                    result = get_current_time()

                elif tool_call.function.name == "save_note":
                    args = json.loads(tool_call.function.arguments)
                    result = save_note(args["note"])

                elif tool_call.function.name == "write_file":
                    args = json.loads(tool_call.function.arguments)
                    result = write_file(args["filename"], args["content"])

                elif tool_call.function.name == "read_file":
                    args = json.loads(tool_call.function.arguments)
                    result = read_file(args["filename"])

                else:
                    result = f"Unknown tool: {tool_call.function.name}"

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": tool_call.function.name,
                    "content": result
                })

            second_response = client.chat.completions.create(
                model=MODEL,
                messages=messages
            )
            reply = second_response.choices[0].message.content
        else:
            reply = response_message.content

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
