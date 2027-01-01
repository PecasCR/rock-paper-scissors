import random

CHOICES = ("rock", "paper", "scissors")
WINNING_PAIRS = {
    ("rock", "scissors"),
    ("paper", "rock"),
    ("scissors", "paper"),
}


def get_computer_choice() -> str:
    return random.choice(CHOICES)


def determine_winner(player: str, computer: str) -> str:
    if player == computer:
        return "tie"
    if (player, computer) in WINNING_PAIRS:
        return "player"
    return "computer"


def play_game() -> None:
    player_score = 0
    computer_score = 0
    ties = 0

    print("Rock, Paper, Scissors! Type 'quit' to stop.\n")

    while True:
        player_choice = input("Choose rock, paper, or scissors: ").strip().lower()

        if player_choice == "quit":
            break

        if player_choice not in CHOICES:
            print("Invalid choice. Try again.\n")
            continue

        computer_choice = get_computer_choice()
        result = determine_winner(player_choice, computer_choice)

        print(f"You chose {player_choice} | Computer chose {computer_choice}")

        if result == "tie":
            ties += 1
            print("It's a tie!")
        elif result == "player":
            player_score += 1
            print("You win this round!")
        else:
            computer_score += 1
            print("Computer wins this round!")

        print(
            f"Score -> You: {player_score} | Computer: {computer_score} | Ties: {ties}\n"
        )

    print("\nFinal Score:")
    print(f"You: {player_score} | Computer: {computer_score} | Ties: {ties}")
    print("Thanks for playing!")


if __name__ == "__main__":
    play_game()
