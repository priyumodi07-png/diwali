import random

# Step 1: Define choices
choices = ["stone", "paper", "scissors"]

# Step 2: Take user input
user_choice = input("Enter your choice (stone/paper/scissors): ").lower()

# Step 3: Generate computer choice
computer_choice = random.choice(choices)

print(f"\nYou chose: {user_choice}")
print(f"Computer chose: {computer_choice}\n")

# Step 4: Decide winner
if user_choice == computer_choice:
    print("Result: It's a Tie!")
elif (user_choice == "stone" and computer_choice == "scissors") or \
     (user_choice == "paper" and computer_choice == "stone") or \
     (user_choice == "scissors" and computer_choice == "paper"):
    print("Result: You Win!")
else:
    print("Result: Computer Wins!")
