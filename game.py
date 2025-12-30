import random
import time

def number_guessing_game():
    print("\n==== NUMBER GUESSING GAME ====")
    print("I'm thinking of a number between 1 and 100...")
    
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    
    # Optional: Create some suspense    print("Thinking of a number", end="")
    for _ in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    print("\nOk, I've got it!")
    print(f"You have {max_attempts} attempts to guess my number.")
    
    while attempts < max_attempts:
        # Get player's guess
        try:
            guess = input(f"\nAttempt {attempts + 1}/{max_attempts}. Enter your guess (1-100): ")
            guess = int(guess)
            
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue
                
        except ValueError:
            print("That's not a valid number! Try again.")
            continue
            
        # Count the attempt
        attempts += 1
        
        # Check the guess
        if guess < secret_number:
            print("Too low!")
            if max_attempts - attempts > 0:
                print(f"You have {max_attempts - attempts} attempts remaining.")
        elif guess > secret_number:
            print("Too high!")
            if max_attempts - attempts > 0:
                print(f"You have {max_attempts - attempts} attempts remaining.")
        else:
            print(f"\nCongratulations! You guessed the number {secret_number} correctly!")
            print(f"It took you {attempts} attempt(s).")
            return
    
    # Player used all attempts
    print(f"\nGame over! You've used all {max_attempts} attempts.")
    print(f"The number I was thinking of was {secret_number}.")
    
# Ask if player wants to play again
def main():
    play_again = "yes"
    
    while play_again.lower() in ["yes", "y"]:
        number_guessing_game()
        play_again = input("\nDo you want to play again? (yes/no): ")
        
    print("\nThanks for playing! Goodbye!")

if __name__ == "__main__":
    main()