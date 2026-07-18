import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

print("===================================")
print(" ROCK PAPER SCISSORS CHAMPIONSHIP ")
print("===================================")

while True:

    user_choice = input(
        "\nChoose Rock, Paper or Scissors: "
    ).lower()

    if user_choice not in choices:
        print("Invalid Choice!")
        continue

    computer_choice = random.choice(choices)

    print("\nYou Chose:", user_choice)
    print("Computer Chose:", computer_choice)

    if user_choice == computer_choice:
        print("Match Tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or
        (user_choice == "paper" and computer_choice == "rock")
        or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You Win This Round!")
        user_score += 1

    else:
        print("Computer Wins This Round!")
        computer_score += 1

    print("\n===== SCOREBOARD =====")
    print("You      :", user_score)
    print("Computer :", computer_score)

    again = input("\nPlay Again? (yes/no): ").lower()

    if again != "yes":
        break

print("\n===== FINAL RESULT =====")

if user_score > computer_score:
    print(" You Won The Championship!")

elif computer_score > user_score:
    print(" Computer Won The Championship!")

else:
    print("Championship Draw!")

print("\nFinal Score")
print("You      :", user_score)
print("Computer :", computer_score)