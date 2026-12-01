import argparse
import json
import os
import sys

from dotenv import load_dotenv

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()


def main():
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key == None:
        raise RuntimeError("API key not found.")
    from openai import OpenAI

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )

        message = response.choices[0].message
        messages.append(message)

        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            if response.usage != None:
                print(f"Prompt tokens: {response.usage.prompt_tokens}")
                print(f"Response tokens: {response.usage.completion_tokens}")
            else:
                raise RuntimeError("`usage` property on response object not found")

        if message.tool_calls == "" or message.tool_calls == None:
            print(f"Message content: {message.content}")
            return

        for tool_call in message.tool_calls:
            # function_args = json.loads(tool_call.function.arguments or "{}")
            result_message = call_function(tool_call)
            if result_message["content"] == None:
                raise Exception("Message content should not be empty.")

            if args.verbose == True:
                print(f"-> {result_message['content']}")
            messages.append(result_message)

    print("Maximum number of turns reached.")
    sys.exit(1)


if __name__ == "__main__":
    main()
