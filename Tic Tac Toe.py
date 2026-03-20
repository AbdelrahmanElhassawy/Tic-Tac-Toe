import random


def make_board():
    return [' '] * 9


def display_board(board):
    print("\n")
    print(f"  {board[0]} | {board[1]} | {board[2]}       1 | 2 | 3")
    print("  --|---|--       --|---|--")
    print(f"  {board[3]} | {board[4]} | {board[5]}       4 | 5 | 6")
    print("  --|---|--       --|---|--")
    print(f"  {board[6]} | {board[7]} | {board[8]}       7 | 8 | 9")
    print("\n")


WINS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def check_winner(board, mark):
    return any(board[a] == board[b] == board[c] == mark for a, b, c in WINS)


def is_draw(board):
    return ' ' not in board


def empty_cells(board):
    return [i for i, s in enumerate(board) if s == ' ']


def can_win(board, mark):
    for i in empty_cells(board):
        board[i] = mark
        if check_winner(board, mark):
            board[i] = ' '
            return i
        board[i] = ' '
    return None


def computer_move(board):
    move = can_win(board, 'O')
    if move is not None:
        return move
    move = can_win(board, 'X')
    if move is not None:
        return move
    if board[4] == ' ':
        return 4
    corners = [i for i in (0, 2, 6, 8) if board[i] == ' ']
    if corners:
        return random.choice(corners)
    return random.choice(empty_cells(board))


def player_move(board):
    while True:
        try:
            choice = int(input("  Your move (1-9): ")) - 1
            if choice not in range(9):
                print("Enter a number between 1 and 9.")
            elif board[choice] != ' ':
                print("That cell is already taken. Try another.")
            else:
                return choice
        except ValueError:
            print("Please enter a valid number.")


def play():
    board = make_board()
    print("\n" + "="*40)
    print("       TIC-TAC-TOE  —  You: X  |  CPU: O")
    print("="*40)
    display_board(board)

    turn = random.choice(['player', 'computer'])
    print(f"  {'You go first!' if turn == 'player' else 'Computer goes first!'}\n")

    while True:
        if turn == 'player':
            idx = player_move(board)
            board[idx] = 'X'
            display_board(board)
            if check_winner(board, 'X'):
                print("You win! Congratulations!\n")
                return 'player'
            if is_draw(board):
                print("It's a draw!\n")
                return 'draw'
            turn = 'computer'

        else:
            print("Computer is thinking …")
            idx = computer_move(board)
            board[idx] = 'O'
            display_board(board)
            if check_winner(board, 'O'):
                print("Computer wins! Better luck next time.\n")
                return 'computer'
            if is_draw(board):
                print("It's a draw!\n")
                return 'draw'
            turn = 'player'


def main():
    scores = {'player': 0, 'computer': 0, 'draw': 0}

    while True:
        result = play()
        scores[result] += 1

        print(
            f"  📊  Score  —  You: {scores['player']}  |  CPU: {scores['computer']}  |  Draws: {scores['draw']}")
        again = input("\n  Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("\n  Thanks for playing! Goodbye 👋\n")
            break


if __name__ == "__main__":
    main()
