faq ={
    "who is gargi" :"She is my creator. She is my Maalik.",
    "what is python": "Python is a programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a subset of AI.",
    "who are you": "Kon me???...Me aapka naukar maalik.",
    "who is ayush": "Chote Maalik.",
    "who is kanhaiya": "Fullstack Chaiwala.",
    "who is urvashi" : "HR Meeeeeeem.",
    "who is sejal": "newly married cutiiee. Btw belated 3 month anniversary to her."
}

print("Welcome to FAQ Chatbot")
print("Type 'exit' to quit.\n")

# Step 2: Start chat loop
while True:
    user_input = input("You: ").lower()

    # Exit condition
    if user_input == "exit":
        print("Chatbot: Goodbye")
        break

    # Step 3: Check if question exists
    elif user_input in faq:
        print("Chatbot:", faq[user_input])

    else:
        print("Chatbot: Sorry, I don't understand that question.")