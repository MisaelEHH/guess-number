import random
import time

def get_number(message):
    """Prompt the user for a valid integer."""
    while True:
        value = input(message)
        if value.isdigit():
            return int(value)
        print ("Invalid imput. Please enter valid number.")
def choose_difficulty():
    """Allow the user to choose a difficulty level."""
    print("\nChooose difficulty")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")
    print("4. Insane (1-500, 3 attempts)")

    while True:
        choice = input("\nSelect difficulty(1-4): ")
        difficulty_options = {
            "1": (50, 10),
            "2": (100, 7),
            "3": (200, 5),
            "4": (500, 3),
            }
        if choice in difficulty_options:
            return difficulty_options[choice]
        print("Invalida option. Chose 1-4.")
def play_round(max_number, max_attempts):
    """Play a single roud of the game"""
    secret = random.randint(1,max_number)
    attempts = 0
    score = 0
    print(f"I'm thinking of a number between 1 and {max_number}")
    print(f"You have {max_attempts} attemps!\n")
    while attempts < max_attempts:
        guess = get_number("Your guess: ")
        attempts += 1

        if guess < secret:
            print("❌⬇️Too low!⬇️")
        elif guess > secret:
            print("❌🔼Too high!🔼")
        else:
            print(f"🎯Correct. The number was {secret}.🎯")
            score = (max_attempts-attempts+1)*10
            print(f"🏅Your score for this round: {score}")
            return score
        attempts_left = max_attempts - attempts
        if attempts_left > 0:
            print(f"Atempts left: {attempts_left}\n")
    print(f"Out of attempts! The number was {secret}")
    print("Better luck next time")
    return 0
def loading_game():
    print("Generating AI model...")
    time.sleep(6)
    print("Loading sprites...")
    time.sleep(2)
    print("Generating world...")
    time.sleep(3)
    print("Downloading dependencies...")
    time.sleep(5)
def main():
    """Run the game with a reply menu and score tracking"""
    total_score=0
    loading_game()
    print("🎯WELCOME TO THE PRO VERSION OF GUESS THE NUMBER!🎯")

    while True:
        max_number, max_attempts = choose_difficulty() # Very inportant tuple unpacking
        round_score = play_round(max_number, max_attempts)
        total_score += round_score

        print(f"    Total score {total_score}")
        play_again = input ("Play agan? (y/n): ").lower()
        if play_again != "y":
            print("\nThanks for playing!")
            print(f"🏆Final score: {total_score}!")
            break
if __name__ == "__main__":
    main()
