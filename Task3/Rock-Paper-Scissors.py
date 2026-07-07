import random

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(user, computer):
    if user == computer:
        return 'tie'
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'scissors' and computer == 'paper') or \
         (user == 'paper' and computer == 'rock'):
        return 'user'
    else:
        return 'computer'

def play_cli():
    user_score = 0
    computer_score = 0

    print("=" * 40)
    print("   ROCK - PAPER - SCISSORS GAME")
    print("=" * 40)

    while True:
        print("\nChoose one: rock, paper, or scissors")
        user_choice = input("Your choice: ").lower().strip()

        if user_choice not in ['rock', 'paper', 'scissors']:
            print("Invalid choice! Please type rock, paper, or scissors.")
            continue

        computer_choice = get_computer_choice()

        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)

        if result == 'tie':
            print("It's a tie!")
        elif result == 'user':
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        print(f"\nScore -> You: {user_score} | Computer: {computer_score}")

        play_again = input("\nPlay again? (yes/no): ").lower().strip()
        if play_again != 'yes':
            break

    print("\n" + "=" * 40)
    print("           FINAL SCORE")
    print(f"   You: {user_score}  |  Computer: {computer_score}")
    if user_score > computer_score:
        print("   You won overall! Congratulations!")
    elif user_score < computer_score:
        print("   Computer won overall. Better luck next time!")
    else:
        print("   It's an overall tie!")
    print("=" * 40)
    print("Thanks for playing!")

def play_gui():
    import tkinter as tk

    user_score = 0
    computer_score = 0

    BG = "#2c3e50"
    FG = "#ecf0f1"

    def play(user_choice):
        nonlocal user_score, computer_score
        computer_choice = get_computer_choice()
        result = determine_winner(user_choice, computer_choice)

        if result == 'tie':
            outcome, color = "It's a tie!", "#f39c12"
        elif result == 'user':
            outcome, color = "You win!", "#2ecc71"
            user_score += 1
        else:
            outcome, color = "Computer wins!", "#e74c3c"
            computer_score += 1

        choice_label.config(text=f"You chose {user_choice.title()}   |   Computer chose {computer_choice.title()}")
        result_label.config(text=outcome, fg=color)
        score_label.config(text=f"You {user_score}     -     {computer_score} Computer")

    window = tk.Tk()
    window.title("Rock Paper Scissors")
    window.geometry("420x380")
    window.configure(bg=BG)

    tk.Label(window, text="Rock - Paper - Scissors", font=("Helvetica", 20, "bold"),
             bg=BG, fg=FG).pack(pady=25)

    button_frame = tk.Frame(window, bg=BG)
    button_frame.pack()

    button_style = {"font": ("Helvetica", 13, "bold"), "width": 9, "bg": FG,
                     "activebackground": "#bdc3c7", "relief": "flat", "cursor": "hand2"}

    tk.Button(button_frame, text="Rock", command=lambda: play('rock'), **button_style).grid(row=0, column=0, padx=8, ipady=10)
    tk.Button(button_frame, text="Paper", command=lambda: play('paper'), **button_style).grid(row=0, column=1, padx=8, ipady=10)
    tk.Button(button_frame, text="Scissors", command=lambda: play('scissors'), **button_style).grid(row=0, column=2, padx=8, ipady=10)

    choice_label = tk.Label(window, text="Make your move!", font=("Helvetica", 13), bg=BG, fg=FG)
    choice_label.pack(pady=25)

    result_label = tk.Label(window, text="", font=("Helvetica", 16, "bold"), bg=BG)
    result_label.pack(pady=5)

    score_label = tk.Label(window, text="You 0     -     0 Computer", font=("Helvetica", 13), bg=BG, fg=FG)
    score_label.pack(pady=25)

    window.mainloop()

if __name__ == "__main__":
    mode = input("Play in (1) Console or (2) GUI mode? Enter 1 or 2: ").strip()
    if mode == "2":
        play_gui()
    else:
        play_cli()
