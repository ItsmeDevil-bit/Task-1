import random

best_score = None

while True:
    print("\n--- Number Guessing Game ---")
    print("Choose Difficulty:")
    print("1. Easy (1 to 50)")
    print("2. Medium (1 to 100)")
    print("3. Hard (1 to 200)")

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        max_range = 50
    elif choice == "2":
        max_range = 100
    elif choice == "3":
        max_range = 200
    else:
        print("Invalid choice! Defaulting to 1-100.")
        max_range = 100

    number = random.randint(1, max_range)
    attempts = 0

    print(f"\nI have chosen a number between 1 and {max_range}.")

    while True:
        guess = input("Enter your guess: ")

        if not guess.isdigit():
            print("Please enter a valid number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < number:
            print("Too low! Try higher.")
        elif guess > number:
            print("Too high! Try lower.")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break

    # Best score tracking
    if best_score is None or attempts < best_score:
        best_score = attempts
        print("New Best Score!")

    print("Best Attempts So Far:", best_score)

    replay = input("Play again? (yes/no): ").lower()
    if replay != "yes":
        print("Thanks for playing!")
        break