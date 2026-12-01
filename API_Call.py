import os
from anthropic import Anthropic
from dotenv import load_dotenv
load_dotenv()

client = Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
)
model="claude-sonnet-5-5"

def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
    )

    for block in message.content:
        if block.type == "text":
            print(block.text)
            return block.text
    return None


# Start with an empty message list
messages = []

#Add the initial user question
add_user_message(messages, "Define quantum computing in one sentence")

#Get Claude's response
answer = chat(messages)

# Add Claude's response to the conversation history
add_assistant_message(messages, answer)

# Add a follow-up question
add_user_message(messages, "Write another sentence")

# Get the follow-up response with full context
final_answer = chat(messages)

'''message = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "What is quantum computing? Answer in one sentence"
        }
    ],
    extra_headers={"anthropic-workspace-id": "wrkspc_01Ck8WaqrdACZ7pnBtR5SmH3"}
)



for block in message.content:
    if block.type == "text":
        print(block.text)
'''