import random

# rock paper scissors against the computer, first to 3 wins

CHOICES = ["rock", "paper", "scissors"]
# this says what beats what, like rock beats scissors
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def winner(me, cpu):
    # i check who won the round
    if me == cpu:
        return "tie"
    return "me" if BEATS[me] == cpu else "cpu"


def main():
    my_score = 0
    cpu_score = 0
    print("rock paper scissors - first to 3 wins\n")

    # keep going till someone hits 3
    while my_score < 3 and cpu_score < 3:
        me = input("rock / paper / scissors (or q to quit): ").strip().lower()
        if me == "q":
            break
        if me not in CHOICES:
            print("  pick rock, paper or scissors")
            continue

        # cpu just picks random
        cpu = random.choice(CHOICES)
        result = winner(me, cpu)
        print(f"  cpu picked {cpu} ->", end=" ")

        if result == "tie":
            print("tie")
        elif result == "me":
            my_score += 1
            print("you win this round")
        else:
            cpu_score += 1
            print("cpu wins this round")
        print(f"  score: you {my_score} - {cpu_score} cpu\n")

    # whoever has more points wins the match
    if my_score > cpu_score:
        print("you won the match!")
    elif cpu_score > my_score:
        print("cpu won the match :(")
    else:
        print("we stopped early")


if __name__ == "__main__":
    main()
