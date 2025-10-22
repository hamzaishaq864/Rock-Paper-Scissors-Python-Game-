import random  # Import the random module to generate random computer choices

# Define the possible game choices as constants (tuple is used for immutability)
CHOICES = ("ROCK", "PAPER", "SCISSORS")

# Initialize global score counters
wins = 0
losses = 0
ties = 0

def get_user_choice():
    """Ask the user for input and return their choice."""
    while True:
        # Get input and convert to uppercase for consistency
        choice = input("Enter (R)ock, (P)aper, (S)cissors, or (Q)uit: ").strip().upper()
        
        # If player wants to quit the game
        if choice == 'Q':
            return "QUIT"
        # Map short input forms (R/P/S) to full names
        elif choice in ['R', 'ROCK']:
            return "ROCK"
        elif choice in ['P', 'PAPER']:
            return "PAPER"
        elif choice in ['S', 'SCISSORS']:
            return "SCISSORS"
        # Handle invalid input
        else:
            print("Invalid input. Please enter R, P, S, or Q.")

def get_computer_choice():
    """Generate a random choice for the computer."""
    # Randomly select one of the three choices using random.choice()
    return random.choice(CHOICES)

def determine_winner(player, computer):
    """Compare player and computer choices and update scores."""
    global wins, losses, ties  # Access global variables to update scores

    # Case 1: Both choices are the same
    if player == computer:
        ties += 1
        return "It's a tie!"
    
    # Case 2: Player wins (check all possible winning conditions)
    elif (player == "ROCK" and computer == "SCISSORS") or \
         (player == "PAPER" and computer == "ROCK") or \
         (player == "SCISSORS" and computer == "PAPER"):
        wins += 1
        return f"You win! {player} beats {computer}."
    
    # Case 3: Computer wins (any other condition)
    else:
        losses += 1
        return f"You lose! {computer} beats {player}."

def show_score():
    """Display the current score after each round."""
    print(f"Score: Wins: {wins} | Losses: {losses} | Ties: {ties}\n")

def main():
    """Main game loop: handles rounds and quitting."""
    print("Welcome to Rock-Paper-Scissors!")

    while True:
        # Get player's move
        player_choice = get_user_choice()

        # Exit the loop if the player wants to quit
        if player_choice == "QUIT":
            break

        # Get a random move for the computer
        computer_choice = get_computer_choice()

        # Display both choices
        print(f"\nYou chose: {player_choice}")
        print(f"Computer chose: {computer_choice}")

        # Determine and show the result of this round
        result = determine_winner(player_choice, computer_choice)
        print(result)

        # Display updated scores
        show_score()

    # Game end summary
    print(f"Final Score: Wins: {wins} | Losses: {losses} | Ties: {ties}")
    print("Thanks for playing!")

# Entry point — ensures the game only runs when file is executed directly
if __name__ == "__main__":
    main()
