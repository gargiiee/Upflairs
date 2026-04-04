from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

print("🧮 Maths GPT (type 'exit' to quit)\n")

while True:
    user_input = input("Enter your math problem: ")

    if user_input.lower() == "exit":
        print("Goodbye 👋")
        break

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful math tutor. Solve problems step by step."},
            {"role": "user", "content": user_input}
        ]
    )

    print("\nSolution:\n", response.choices[0].message.content)