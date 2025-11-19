from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Game

@login_required
def game_list(request):
    games = Game.objects.all()
    return render(request, 'games/game_list.html', {'games': games})

@login_required
def create_game(request):
    if request.method == 'POST':
        room_name = request.POST.get('room_name')
        if room_name and not Game.objects.filter(room_name=room_name).exists():
            # Crear tablero 3x3 vacío
            board = [["", "", ""], ["", "", ""], ["", "", ""]]
            game = Game(room_name=room_name, owner=request.user, board=board)
            game.save()
        return redirect('game_list')
    return render(request, 'games/create_game.html')

@login_required
def delete_game(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    if request.user == game.owner:
        game.delete()
    return redirect('game_list')

@login_required
def game_view(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    is_owner = request.user == game.owner

    # Preparamos board con índices para el template
    board_rows = []
    for r, row in enumerate(game.board):
        board_row = []
        for c, cell in enumerate(row):
            idx = r * 3 + c
            board_row.append({'value': cell, 'index': idx})
        board_rows.append(board_row)

    if request.method == 'POST' and is_owner and game.state == 'active':
        square = int(request.POST.get('square'))
        row = square // 3
        col = square % 3
        if game.board[row][col] == "":
            game.board[row][col] = "X" if game.active_player == 1 else "O"
            game.active_player = 2 if game.active_player == 1 else 1
            game.save()
        return redirect('game_view', game_id=game.id)

    return render(request, 'games/game_view.html', {
        'game': game,
        'is_owner': is_owner,
        'board_rows': board_rows
    })
