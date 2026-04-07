import random

def get_number(message):
    """Ask the user for valid number and reutrn it as an integer"""
    while True:
        guess = input(message)
        if guess.isdigit():
            return int(guess)
        else:
            print("Invalid input. Please enter a number")
def play_game():
    """Main ganme loop for guessing the number."""
    secret_number = random.randint(1,100)
    attemps = 0
    secret_number = random.randint(1,100)
    print("Welcome to the game Guess the Number")
    print("I'm thinking of a number between 1 and 100")
    while True:
        guess = get_number("Your guess: ")
        attemps += 1
        if guess < secret_number:
            print ("too low")
        elif guess > secret_number:
            print("too high")
        else:
            print(f"Correct! You guess the number in {attemps} attemps.")
            break
def main():
    """Runs the game repeatedly until the user chooses to exit"""
    while True:
        play_game()
        again = input("Do you want to play again? (y/n)").lower()
        if again != "y":
            print("Thanks for playing")
            break
if __name__ == "__main__":
    main()





# Número entre 100 y 1

