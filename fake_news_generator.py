import random

subjects = ["Aliens", "Government", "Technology", "Health", "Economy"]
verbs = ["invades", "controls", "destroys", "improves", "challenges"]
objects = ["Earth", "the economy", "human health", "our future", "society"]

while True:
    user_input = input("Type 'generate' to create a fake news headline or 'exit' to quit: ").strip().lower()
    if user_input == 'exit':
        print("Exiting the fake news generator. Goodbye!")
        break
    elif user_input != 'generate':
        print("Invalid input. Please type 'generate' or 'exit'.")
        continue
    subject = random.choice(subjects)
    verb = random.choice(verbs)
    obj = random.choice(objects)

    print(f"Breaking News: {subject} {verb} {obj}!")
