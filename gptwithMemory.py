from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

print("🤖 Chatbot with Memory (type 'exit' to quit)\n")

# Step 1: Store conversation history
messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye 👋")
        break

    # Step 2: Add user message
    messages.append({"role": "user", "content": user_input})

    # Step 3: Send full conversation
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    reply = response.choices[0].message.content

    # Step 4: Add bot reply to history
    messages.append({"role": "assistant", "content": reply})

    print("Bot:", reply)