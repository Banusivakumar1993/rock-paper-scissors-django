from django.shortcuts import render
from .logic import get_computer_choice, decide_winner

# GLOBAL SCORES

player_score = 0
computer_score = 0

def index(request):
    return render(request, 'index.html')

def game(request):

    global player_score
    global computer_score

    result = None
    user_choice = None
    computer_choice = None

    # RESET BUTTON

    if request.method == "POST" and "reset" in request.POST:

        player_score = 0
        computer_score = 0

    # GAME PLAY

    elif request.method == "POST":

        user_choice = request.POST.get("choice")

        computer_choice = get_computer_choice()

        result = decide_winner(user_choice, computer_choice)

        # UPDATE SCORES

        if result == "win":
            player_score += 1

        elif result == "lose":
            computer_score += 1

    context = {
        "result": result,
        "user": user_choice,
        "computer": computer_choice,
        "player_score": player_score,
        "computer_score": computer_score
    }

    return render(request, 'game.html', context)